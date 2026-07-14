# app.py – Content Intelligence Studio
from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
from datetime import datetime
from utils.styles import get_css
from utils.extractors import extract_text, _is_youtube, YOUTUBE_UNAVAILABLE
from utils.ai_processor import analyze_content
from utils.file_handler import save_to_history, load_history, clear_history

st.set_page_config(
    page_title="Content Intelligence Studio",
    page_icon="🔮",
    layout="wide",
    initial_sidebar_state="expanded",
)
st.markdown(get_css(), unsafe_allow_html=True)

# ── Session state ──────────────────────────────────────────────────────────────
DEFAULTS = {
    "analysis": None, "input_text": "", "file_name": "",
    "analysis_b": None, "input_text_b": "", "file_name_b": "",
    "response_length": "Detailed", "compare_mode": False,
    "history": load_history(),
    "last_uploaded_name": "",
    "last_uploaded_name_b": "",
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Card renderer ──────────────────────────────────────────────────────────────
_COLORS = ["blue", "violet", "emerald", "amber"]
_cc = {}

def render_card(icon, title, content, suffix=""):
    k = suffix or "_"
    _cc[k] = _cc.get(k, 0)
    color = _COLORS[_cc[k] % len(_COLORS)]
    _cc[k] += 1
    if isinstance(content, list):
        body = "<ul class='result-list'>" + "".join(f"<li>{i}</li>" for i in content) + "</ul>"
    else:
        body = f"<p class='result-text'>{content}</p>"
    st.markdown(f"""
<div class="glass-card">
  <div class="card-header">
    <div class="card-icon-wrap {color}">{icon}</div>
    <span class="card-title">{title}</span>
  </div>
  <div class="card-body">{body}</div>
</div>""", unsafe_allow_html=True)

def run_analysis(text, length, label=""):
    if not text or not text.strip():
        st.error("⚠️ No content to analyse. Please upload a file, enter a URL, or paste text first.")
        return None
    wc = len(text.split())
    if wc < 10:
        st.error(f"⚠️ Only {wc} words found — not enough to analyse. Please provide more content.")
        return None
    with st.spinner(f"🔮 Analysing {label or 'content'} with Gemini AI…"):
        result = analyze_content(text, length)
    if result and result.get("tone") == "Error":
        code = result.get("_error_code", "")
        if "QUOTA_EXCEEDED" in code:
            st.error(
                "⏱️ **API Quota Exceeded** — Free tier limit hit.\n\n"
                "**Fix options:**\n"
                "1. Wait **1 minute** then click Analyse Now again\n"
                "2. Get a **new free API key** → [aistudio.google.com](https://aistudio.google.com) → paste in `.env` file"
            )
        else:
            st.error(f"❌ Analysis failed. Check your API key in `.env` file.\n\nError: `{code[:150]}`")
        return None
    return result

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
<div class="sidebar-brand">
  <div class="brand-logo">🔮</div>
  <div class="brand-name">Content<br><span>Intelligence</span> Studio</div>
</div>""", unsafe_allow_html=True)

    st.markdown('<p class="sidebar-section-title">⚙️ Settings</p>', unsafe_allow_html=True)
    st.session_state.response_length = st.selectbox(
        "Response length", ["Concise", "Detailed", "Comprehensive"],
        index=["Concise","Detailed","Comprehensive"].index(st.session_state.response_length),
        label_visibility="collapsed",
    )
    st.session_state.compare_mode = st.toggle(
        "🔀 Compare two documents", value=st.session_state.compare_mode
    )

    st.markdown("---")
    st.markdown('<p class="sidebar-section-title">📊 Session Stats</p>', unsafe_allow_html=True)
    hist = load_history()
    st.session_state.history = hist
    c1, c2 = st.columns(2)
    c1.metric("Analyses", len(hist))
    c2.metric("Docs", len([h for h in hist if h.get("file_name")]))

    st.markdown("---")
    st.markdown('<p class="sidebar-section-title">🕑 Recent History</p>', unsafe_allow_html=True)
    if hist:
        for i, item in enumerate(reversed(hist[-5:])):
            label = (item.get("file_name") or item.get("source","Untitled"))[:28]
            ts = item.get("timestamp","")[:16].replace("T"," ")
            if st.button(f"📄 {label}", key=f"hist_{i}", help=f"Analysed at {ts}"):
                st.session_state.analysis = item["analysis"]
                st.session_state.file_name = label
                st.rerun()
        if st.button("🗑️ Clear all history", key="clear_hist"):
            clear_history()
            st.session_state.history = []
            st.rerun()
    else:
        st.caption("No history yet.")

    st.markdown("---")
    st.markdown('<div class="sidebar-footer">Made with ❤️ · <a href="https://github.com" target="_blank">GitHub</a></div>', unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown("""
<div class="main-header">
  <div class="header-badge">✦ AI-Powered · Gemini 2.0 Flash</div>
  <h1>Content <span>Intelligence</span> Studio</h1>
  <p>Upload any document or paste a URL — get instant AI-powered insights</p>
</div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# INPUT PANEL FUNCTION
# ══════════════════════════════════════════════════════════════════════════════
def render_input_panel(suffix="A"):
    key_text = "input_text"   if suffix == "A" else "input_text_b"
    key_name = "file_name"    if suffix == "A" else "file_name_b"
    key_lun  = "last_uploaded_name" if suffix == "A" else "last_uploaded_name_b"

    tab_file, tab_url, tab_paste = st.tabs(["📁 File Upload", "🔗 URL / YouTube", "✏️ Paste Text"])

    # ── FILE UPLOAD ───────────────────────────────────────────────────────────
    with tab_file:
        uploaded = st.file_uploader(
            "Upload file",
            type=["pdf", "docx", "txt"],
            key=f"uploader_{suffix}",
            label_visibility="collapsed",
            help="PDF, DOCX, or TXT — up to 200 MB",
        )
        if uploaded:
            if uploaded.name != st.session_state[key_lun]:
                st.session_state[key_lun] = uploaded.name
                st.session_state[key_name] = uploaded.name
                with st.spinner(f"Extracting text from {uploaded.name}…"):
                    raw = extract_text(uploaded)
                st.session_state[key_text] = raw

            raw = st.session_state[key_text]
            if raw and len(raw.split()) >= 10:
                st.markdown(
                    f'<div class="file-badge">📄 {uploaded.name} &nbsp;·&nbsp; {uploaded.size//1024} KB &nbsp;·&nbsp; {len(raw.split()):,} words</div>',
                    unsafe_allow_html=True,
                )
                st.success(f"✅ Ready to analyse — {len(raw.split()):,} words extracted")
            elif raw:
                st.warning("⚠️ Very little text extracted. File may be image-based (scanned PDF).")
            else:
                st.error("❌ Could not extract text. Try a different file format.")

    # ── URL / YOUTUBE ─────────────────────────────────────────────────────────
    with tab_url:
        url = st.text_input(
            "URL",
            key=f"url_{suffix}",
            placeholder="https://example.com/article   or   https://youtube.com/watch?v=...",
            label_visibility="collapsed",
        )
        if url and url != st.session_state.get(f"_last_url_{suffix}", ""):
            st.session_state[f"_last_url_{suffix}"] = url
            st.session_state[key_name] = url[:60]
            is_yt = _is_youtube(url)
            with st.spinner("Fetching content…"):
                raw = extract_text(url)

            # ── YOUTUBE UNAVAILABLE (sentinel check) ─────────────────────────
            if raw == YOUTUBE_UNAVAILABLE:
                st.session_state[key_text] = ""
                from utils.extractors import _get_video_id
                vid_id = _get_video_id(url) or "unknown"
                st.error(f"❌ **YouTube transcript not available** (Video ID: `{vid_id}`)")
                st.info(
                    "**Possible reasons & fixes:**\n\n"
                    "**1. VPN server issue (most likely)** — Windscribe mein Germany/Wurstchen ki "
                    "jagah **US** ya **Canada** server select karo, phir app restart karo\n\n"
                    "**2. yt-dlp fallback install karo** (stronger bypass):\n"
                    "```\npython -m pip install yt-dlp\n```\n"
                    "Phir app restart karo — automatically use ho ga\n\n"
                    "**3. Video has no captions** — Browser mein video kholo → "
                    "Settings (gear icon) → Subtitles check karo. Agar captions nahi hain "
                    "to transcript bhi nahi milega\n\n"
                    "**4. Manual fix** — YouTube video page pe **'...' → Show transcript** "
                    "click karo, text copy karo, **Paste Text** tab mein paste karo"
                )
            else:
                st.session_state[key_text] = raw
                wc = len(raw.split()) if raw else 0

                if wc >= 30:
                    st.success(f"✅ Fetched {wc:,} words — ready to analyse")
                elif is_yt and wc < 30:
                    from utils.extractors import _get_video_id
                    vid_id = _get_video_id(url) or "unknown"
                    st.error(f"❌ **YouTube transcript not available** (Video ID: `{vid_id}`)")
                    st.info(
                        "**Quick fix:** VPN on karo (US/Canada server) → app restart karo → dobara try karo"
                    )
                elif wc >= 1:
                    st.warning(
                        f"⚠️ Only {wc} words fetched — site is JavaScript-rendered.\n\n"
                        "**Fix:** Page kholo browser mein → Ctrl+A → Ctrl+C → **Paste Text** tab mein paste karo."
                    )
                else:
                    st.error(
                        "❌ Could not fetch this site. It likely blocks scrapers.\n\n"
                        "**Fix:** Page text manually copy karo → **Paste Text** tab use karo."
                    )

        elif url and st.session_state.get(f"_last_url_{suffix}") == url:
            raw = st.session_state[key_text]
            wc = len(raw.split()) if raw else 0
            if wc >= 30:
                st.success(f"✅ {wc:,} words fetched — ready to analyse")

    # ── PASTE TEXT ────────────────────────────────────────────────────────────
    with tab_paste:
        pasted = st.text_area(
            "Paste text",
            value=st.session_state[key_text],
            height=220,
            key=f"textarea_{suffix}",
            label_visibility="collapsed",
            placeholder="Paste any article, report, job description, email, or any text here…",
        )
        if pasted != st.session_state[key_text]:
            st.session_state[key_text] = pasted
            if not pasted.strip():
                st.session_state[key_name] = ""

        if pasted.strip():
            wc = len(pasted.split())
            st.caption(f"📝 {wc:,} words ready to analyse")

# ══════════════════════════════════════════════════════════════════════════════
# RENDER INPUT(S)
# ══════════════════════════════════════════════════════════════════════════════
if st.session_state.compare_mode:
    colA, colB = st.columns(2)
    with colA:
        st.markdown('<p class="compare-doc-label">📄 Document A</p>', unsafe_allow_html=True)
        with st.container(border=True):
            render_input_panel("A")
    with colB:
        st.markdown('<p class="compare-doc-label">📄 Document B</p>', unsafe_allow_html=True)
        with st.container(border=True):
            render_input_panel("B")
else:
    with st.container(border=True):
        render_input_panel("A")

# ── Analyse button ─────────────────────────────────────────────────────────────
st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
_, mid, _ = st.columns([1, 2, 1])
with mid:
    clicked = st.button("🚀 Analyse Now", use_container_width=True, type="primary", key="analyse_btn")

if clicked:
    _cc.clear()
    name_a = st.session_state.file_name or "Document A"
    result_a = run_analysis(st.session_state.input_text, st.session_state.response_length, name_a)
    if result_a:
        st.session_state.analysis = result_a
        save_to_history({
            "timestamp": datetime.now().isoformat(),
            "file_name": st.session_state.file_name,
            "source": "file/url/paste",
            "analysis": result_a,
        })

    if st.session_state.compare_mode:
        name_b = st.session_state.file_name_b or "Document B"
        result_b = run_analysis(st.session_state.input_text_b, st.session_state.response_length, name_b)
        if result_b:
            st.session_state.analysis_b = result_b

    st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# RESULTS
# ══════════════════════════════════════════════════════════════════════════════
def render_full_analysis(analysis: dict, suffix: str = ""):
    if not analysis:
        return
    _cc[suffix or "_"] = 0

    render_card("📌", "Executive Summary",   analysis.get("summary","N/A"),  suffix)
    render_card("🔑", "Key Takeaways",       analysis.get("takeaways",[]),   suffix)
    render_card("💡", "Actionable Insights", analysis.get("insights",[]),    suffix)
    render_card("🧩", "Main Themes",         analysis.get("themes",[]),      suffix)

    sentiment = analysis.get("sentiment","Neutral")
    tone      = analysis.get("tone","Informative")
    tags      = ", ".join(analysis.get("tags",[]))

    st.markdown(f"""
<div class="metrics-row">
  <div class="metric-chip">😊 Sentiment: <strong>{sentiment}</strong></div>
  <div class="metric-chip">🎙️ Tone: <strong>{tone}</strong></div>
  <div class="metric-chip">🏷️ Tags: <strong>{tags}</strong></div>
</div>""", unsafe_allow_html=True)

    report = (
        f"# Content Intelligence Report\n\n"
        f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}\n\n"
        f"## Executive Summary\n{analysis.get('summary','')}\n\n"
        f"## Key Takeaways\n" + "\n".join(f"- {t}" for t in analysis.get("takeaways",[])) +
        f"\n\n## Actionable Insights\n" + "\n".join(f"- {i}" for i in analysis.get("insights",[])) +
        f"\n\n## Main Themes\n" + "\n".join(f"- {th}" for th in analysis.get("themes",[])) +
        f"\n\n---\n**Sentiment:** {sentiment} | **Tone:** {tone}\n**Tags:** {tags}\n"
    )
    st.download_button(
        "⬇️ Download Full Report (.md)",
        data=report,
        file_name=f"report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
        mime="text/markdown",
        key=f"dl_{suffix or 'a'}_{len(report)}",
    )


if st.session_state.analysis:
    st.markdown("""
<div class="results-header"><h2>📊 Analysis Results</h2></div>
<div class="results-divider"></div>""", unsafe_allow_html=True)

    if st.session_state.compare_mode and st.session_state.analysis_b:
        cA, cB = st.columns(2)
        with cA:
            st.markdown('<span class="compare-label">Document A</span>', unsafe_allow_html=True)
            render_full_analysis(st.session_state.analysis, "a")
        with cB:
            st.markdown('<span class="compare-label">Document B</span>', unsafe_allow_html=True)
            render_full_analysis(st.session_state.analysis_b, "b")
    else:
        render_full_analysis(st.session_state.analysis)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-footer">
  🔮 Content Intelligence Studio &nbsp;·&nbsp; Powered by Google Gemini 2.0 &nbsp;·&nbsp;
  <a href="https://github.com" target="_blank">GitHub</a>
</div>""", unsafe_allow_html=True)
