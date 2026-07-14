# utils/styles.py – Content Intelligence Studio (Premium Light Theme)
def get_css() -> str:
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

/* ── Design Tokens ───────────────────────────────── */
:root {
  --white:         #ffffff;
  --gray-50:       #f9fafb;
  --gray-100:      #f3f4f6;
  --gray-200:      #e5e7eb;
  --gray-300:      #d1d5db;
  --gray-400:      #9ca3af;
  --gray-500:      #6b7280;
  --gray-600:      #4b5563;
  --gray-700:      #374151;
  --gray-900:      #111827;

  --blue-50:       #eff6ff;
  --blue-100:      #dbeafe;
  --blue-500:      #3b82f6;
  --blue-600:      #2563eb;
  --blue-700:      #1d4ed8;

  --violet-50:     #f5f3ff;
  --violet-500:    #8b5cf6;
  --violet-600:    #7c3aed;

  --emerald-50:    #ecfdf5;
  --emerald-500:   #10b981;
  --emerald-600:   #059669;

  --rose-50:       #fff1f2;
  --rose-500:      #f43f5e;

  --amber-50:      #fffbeb;
  --amber-500:     #f59e0b;

  --surface:       #ffffff;
  --surface-raised:#f8faff;
  --page-bg:       #f1f5f9;

  --border-light:  #e8ecf4;
  --border-focus:  #3b82f6;

  --text-1:        #0f172a;
  --text-2:        #334155;
  --text-3:        #64748b;
  --text-4:        #94a3b8;

  --radius-sm:     8px;
  --radius-md:     12px;
  --radius-lg:     16px;
  --radius-xl:     20px;
  --radius-2xl:    24px;

  --shadow-xs:     0 1px 2px rgba(15,23,42,0.06);
  --shadow-sm:     0 1px 3px rgba(15,23,42,0.08), 0 1px 2px rgba(15,23,42,0.04);
  --shadow-md:     0 4px 6px rgba(15,23,42,0.05), 0 2px 4px rgba(15,23,42,0.04);
  --shadow-lg:     0 10px 15px rgba(15,23,42,0.06), 0 4px 6px rgba(15,23,42,0.04);
  --shadow-blue:   0 4px 14px rgba(37,99,235,0.2);
  --shadow-blue-lg:0 8px 25px rgba(37,99,235,0.25);
}

/* ── Base ────────────────────────────────────────── */
html, body, [class*="css"] {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  color: var(--text-1) !important;
  -webkit-font-smoothing: antialiased !important;
}

.stApp {
  background: var(--page-bg) !important;
  background-image:
    radial-gradient(ellipse 900px 500px at 50% -100px, rgba(59,130,246,0.07) 0%, transparent 70%),
    radial-gradient(ellipse 600px 400px at 100% 600px, rgba(139,92,246,0.04) 0%, transparent 65%) !important;
}

/* ── Sidebar ─────────────────────────────────────── */
[data-testid="stSidebar"] {
  background: var(--white) !important;
  border-right: 1px solid var(--border-light) !important;
  box-shadow: 1px 0 0 var(--border-light), 4px 0 20px rgba(15,23,42,0.03) !important;
}
[data-testid="stSidebar"] > div { padding: 0 !important; }
[data-testid="stSidebar"] .block-container { padding: 1.25rem 1rem !important; }

/* Brand */
.sidebar-brand {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 1.25rem 1rem 1rem;
  border-bottom: 1px solid var(--border-light);
  margin-bottom: 1.25rem;
}
.brand-logo {
  width: 38px; height: 38px;
  background: linear-gradient(135deg, #3b82f6, #8b5cf6);
  border-radius: 10px;
  display: flex; align-items: center; justify-content: center;
  font-size: 1.2rem;
  box-shadow: 0 2px 8px rgba(59,130,246,0.3);
  flex-shrink: 0;
}
.brand-name {
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 0.85rem;
  font-weight: 700;
  color: var(--text-1);
  line-height: 1.2;
}
.brand-name span { color: var(--blue-600); }

/* Sidebar section label */
.sidebar-section-title {
  font-size: 0.62rem !important;
  font-weight: 600 !important;
  letter-spacing: 0.1em !important;
  text-transform: uppercase !important;
  color: var(--text-4) !important;
  margin: 0 0 0.5rem !important;
  padding: 0 !important;
}

/* Sidebar history card */
.hist-card {
  background: var(--gray-50);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-md);
  padding: 0.5rem 0.7rem;
  font-size: 0.78rem;
  color: var(--text-2);
  cursor: pointer;
  transition: all 0.15s;
  margin-bottom: 0.4rem;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.hist-card:hover { background: var(--blue-50); border-color: var(--blue-500); color: var(--blue-600); }

.sidebar-footer {
  font-size: 0.7rem;
  color: var(--text-4);
  text-align: center;
  padding: 0.75rem 0 0.25rem;
  border-top: 1px solid var(--border-light);
  margin-top: 0.5rem;
}
.sidebar-footer a { color: var(--blue-600); text-decoration: none; font-weight: 500; }

/* ── Main header ─────────────────────────────────── */
.main-header {
  text-align: center;
  padding: 3rem 1rem 2rem;
  animation: fadeUp 0.5s ease both;
}
.header-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: var(--blue-50);
  border: 1px solid var(--blue-100);
  border-radius: 999px;
  padding: 0.3rem 0.85rem;
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--blue-600);
  letter-spacing: 0.04em;
  margin-bottom: 1rem;
}
.main-header h1 {
  font-family: 'Plus Jakarta Sans', sans-serif !important;
  font-size: clamp(2rem, 4.5vw, 3.2rem) !important;
  font-weight: 800 !important;
  letter-spacing: -0.03em !important;
  color: var(--text-1) !important;
  margin-bottom: 0.6rem !important;
  line-height: 1.15 !important;
}
.main-header h1 span {
  background: linear-gradient(135deg, var(--blue-600) 0%, var(--violet-500) 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
.main-header p {
  color: var(--text-3) !important;
  font-size: 1rem !important;
  font-weight: 400 !important;
  max-width: 480px;
  margin: 0 auto !important;
  line-height: 1.6 !important;
}

/* ── Input Panel ─────────────────────────────────── */
.input-panel {
  background: var(--surface);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-xl);
  padding: 1.5rem;
  box-shadow: var(--shadow-md);
  transition: box-shadow 0.2s ease;
  animation: fadeUp 0.45s ease both;
}
.input-panel:focus-within {
  box-shadow: var(--shadow-lg), 0 0 0 4px rgba(59,130,246,0.06);
}
.input-title {
  font-family: 'Plus Jakarta Sans', sans-serif !important;
  font-size: 0.78rem !important;
  font-weight: 700 !important;
  color: var(--text-3) !important;
  margin-bottom: 0.75rem !important;
  letter-spacing: 0.02em !important;
  text-transform: uppercase !important;
}

/* ── File badge ──────────────────────────────────── */
.file-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: var(--blue-50);
  border: 1px solid var(--blue-100);
  border-radius: var(--radius-sm);
  padding: 0.35rem 0.8rem;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--blue-700);
  margin: 0.5rem 0;
}

/* ── Loading bar ─────────────────────────────────── */
.loading-bar {
  width: 100%;
  height: 2px;
  background: var(--gray-100);
  border-radius: 1px;
  overflow: hidden;
  margin: 0.5rem 0;
}
.loading-bar-inner {
  height: 100%;
  width: 30%;
  background: linear-gradient(90deg, var(--blue-500), var(--violet-500), var(--blue-500));
  background-size: 200%;
  border-radius: 1px;
  animation: shimmer 1.5s ease infinite;
}
@keyframes shimmer { 0% { transform: translateX(-200%); } 100% { transform: translateX(500%); } }

/* ── Results section ─────────────────────────────── */
.results-header {
  margin: 2.5rem 0 1.25rem;
  animation: fadeUp 0.4s ease both;
}
.results-header h2 {
  font-family: 'Plus Jakarta Sans', sans-serif !important;
  font-size: 1.25rem !important;
  font-weight: 700 !important;
  color: var(--text-1) !important;
  margin: 0 !important;
  letter-spacing: -0.02em;
  display: flex;
  align-items: center;
  gap: 8px;
}
.results-divider {
  height: 1px;
  background: linear-gradient(90deg, var(--border-light), transparent);
  margin: 0.75rem 0 1.5rem;
}

/* ── Cards ───────────────────────────────────────── */
.glass-card {
  background: var(--surface);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-xl);
  padding: 1.4rem 1.5rem;
  margin-bottom: 0.9rem;
  box-shadow: var(--shadow-sm);
  transition: transform 0.2s ease, box-shadow 0.2s ease, border-color 0.2s ease;
  animation: cardIn 0.4s ease both;
}
.glass-card:hover {
  transform: translateY(-2px);
  box-shadow: var(--shadow-lg);
  border-color: var(--border-focus);
}
@keyframes cardIn {
  from { opacity: 0; transform: translateY(16px); }
  to   { opacity: 1; transform: translateY(0); }
}

.card-header {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 1px solid var(--gray-100);
}
.card-icon-wrap {
  width: 32px; height: 32px;
  border-radius: var(--radius-sm);
  display: flex; align-items: center; justify-content: center;
  font-size: 0.95rem;
  flex-shrink: 0;
}
.card-icon-wrap.blue    { background: var(--blue-50); }
.card-icon-wrap.violet  { background: var(--violet-50); }
.card-icon-wrap.emerald { background: var(--emerald-50); }
.card-icon-wrap.amber   { background: var(--amber-50); }

.card-title {
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 0.72rem;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--text-3);
}

.result-text {
  color: var(--text-2) !important;
  font-size: 0.93rem !important;
  line-height: 1.75 !important;
  margin: 0 !important;
  font-weight: 400 !important;
}
.result-list {
  margin: 0; padding: 0; list-style: none;
}
.result-list li {
  display: flex;
  gap: 10px;
  color: var(--text-2);
  font-size: 0.9rem;
  line-height: 1.6;
  padding: 0.45rem 0;
  border-bottom: 1px solid var(--gray-100);
}
.result-list li:last-child { border-bottom: none; }
.result-list li::before {
  content: "";
  width: 6px; height: 6px;
  background: linear-gradient(135deg, var(--blue-500), var(--violet-500));
  border-radius: 50%;
  flex-shrink: 0;
  margin-top: 0.45rem;
}

/* ── Metrics row ─────────────────────────────────── */
.metrics-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin: 1rem 0 1.5rem;
}
.metric-chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  background: var(--gray-50);
  border: 1px solid var(--border-light);
  border-radius: 999px;
  padding: 0.3rem 0.85rem;
  font-size: 0.78rem;
  color: var(--text-3);
  transition: all 0.15s;
  font-weight: 400;
}
.metric-chip:hover {
  background: var(--blue-50);
  border-color: var(--blue-500);
  color: var(--blue-700);
}
.metric-chip strong { color: var(--text-1); font-weight: 600; }

/* ── Compare label ───────────────────────────────── */
.compare-label {
  display: inline-block;
  background: linear-gradient(135deg, var(--blue-50), var(--violet-50));
  border: 1px solid var(--blue-100);
  border-radius: 999px;
  padding: 0.25rem 0.85rem;
  font-size: 0.75rem !important;
  font-weight: 700 !important;
  color: var(--blue-600) !important;
  margin-bottom: 0.75rem !important;
  letter-spacing: 0.05em;
}

/* ── Buttons ─────────────────────────────────────── */
.stButton > button {
  background: var(--white) !important;
  border: 1px solid var(--border-light) !important;
  color: var(--text-2) !important;
  font-family: 'Inter', sans-serif !important;
  font-weight: 500 !important;
  font-size: 0.85rem !important;
  border-radius: var(--radius-md) !important;
  padding: 0.45rem 1rem !important;
  transition: all 0.15s ease !important;
  box-shadow: var(--shadow-xs) !important;
  letter-spacing: 0 !important;
}
.stButton > button:hover {
  background: var(--gray-50) !important;
  border-color: var(--gray-300) !important;
  box-shadow: var(--shadow-sm) !important;
  transform: none !important;
}
.stButton > button[kind="primary"] {
  background: linear-gradient(135deg, var(--blue-600) 0%, var(--violet-600) 100%) !important;
  border: none !important;
  color: #ffffff !important;
  font-weight: 600 !important;
  font-size: 0.95rem !important;
  padding: 0.65rem 2rem !important;
  border-radius: var(--radius-lg) !important;
  box-shadow: var(--shadow-blue) !important;
  letter-spacing: -0.01em !important;
}
.stButton > button[kind="primary"]:hover {
  background: linear-gradient(135deg, var(--blue-700) 0%, var(--violet-600) 100%) !important;
  box-shadow: var(--shadow-blue-lg) !important;
  transform: translateY(-1px) !important;
}

/* ── Download button ─────────────────────────────── */
.stDownloadButton > button {
  background: var(--emerald-50) !important;
  border: 1px solid #a7f3d0 !important;
  color: var(--emerald-600) !important;
  border-radius: var(--radius-md) !important;
  font-family: 'Inter', sans-serif !important;
  font-weight: 600 !important;
  font-size: 0.82rem !important;
  transition: all 0.15s !important;
  box-shadow: var(--shadow-xs) !important;
}
.stDownloadButton > button:hover {
  background: #d1fae5 !important;
  box-shadow: 0 4px 12px rgba(16,185,129,0.18) !important;
  transform: translateY(-1px) !important;
}

/* ── Inputs ──────────────────────────────────────── */
.stTextInput > div > input,
.stTextArea > div > textarea {
  background: var(--gray-50) !important;
  border: 1px solid var(--border-light) !important;
  border-radius: var(--radius-md) !important;
  color: var(--text-1) !important;
  font-family: 'Inter', sans-serif !important;
  font-size: 0.9rem !important;
  transition: all 0.15s !important;
  box-shadow: var(--shadow-xs) !important;
}
.stTextInput > div > input:focus,
.stTextArea > div > textarea:focus {
  background: var(--white) !important;
  border-color: var(--blue-500) !important;
  box-shadow: 0 0 0 3px rgba(59,130,246,0.1) !important;
  outline: none !important;
}
.stTextInput > div > input::placeholder,
.stTextArea > div > textarea::placeholder {
  color: var(--text-4) !important;
}

/* ── Tabs ────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
  background: var(--gray-100) !important;
  border-radius: var(--radius-md) !important;
  padding: 3px !important;
  gap: 2px !important;
  border: none !important;
}
.stTabs [data-baseweb="tab"] {
  background: transparent !important;
  border-radius: 9px !important;
  color: var(--text-3) !important;
  font-family: 'Inter', sans-serif !important;
  font-size: 0.8rem !important;
  font-weight: 500 !important;
  border: none !important;
  padding: 0.4rem 0.85rem !important;
  transition: all 0.15s !important;
}
.stTabs [aria-selected="true"] {
  background: var(--white) !important;
  color: var(--text-1) !important;
  box-shadow: var(--shadow-xs) !important;
  font-weight: 600 !important;
}

/* ── Selectbox ───────────────────────────────────── */
.stSelectbox > div > div {
  background: var(--gray-50) !important;
  border: 1px solid var(--border-light) !important;
  border-radius: var(--radius-md) !important;
  color: var(--text-1) !important;
  font-family: 'Inter', sans-serif !important;
  box-shadow: var(--shadow-xs) !important;
}

/* ── Metrics ─────────────────────────────────────── */
[data-testid="stMetricValue"] {
  font-family: 'Plus Jakarta Sans', sans-serif !important;
  font-size: 1.7rem !important;
  font-weight: 800 !important;
  color: var(--blue-600) !important;
  letter-spacing: -0.03em !important;
}
[data-testid="stMetricLabel"] {
  font-size: 0.7rem !important;
  color: var(--text-4) !important;
  font-weight: 500 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.05em !important;
}

/* ── Alerts ──────────────────────────────────────── */
.stSuccess > div {
  background: var(--emerald-50) !important;
  border: 1px solid #a7f3d0 !important;
  border-radius: var(--radius-md) !important;
  border-left: 3px solid var(--emerald-500) !important;
  color: #065f46 !important;
}
.stError > div {
  background: var(--rose-50) !important;
  border: 1px solid #fecdd3 !important;
  border-radius: var(--radius-md) !important;
  border-left: 3px solid var(--rose-500) !important;
  color: #9f1239 !important;
}

/* ── File uploader ───────────────────────────────── */
[data-testid="stFileUploader"] {
  background: var(--gray-50) !important;
  border: 1.5px dashed var(--gray-300) !important;
  border-radius: var(--radius-lg) !important;
  transition: all 0.2s !important;
}
[data-testid="stFileUploader"]:hover {
  border-color: var(--blue-500) !important;
  background: var(--blue-50) !important;
}

/* ── Scrollbar ───────────────────────────────────── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--gray-200); border-radius: 10px; }
::-webkit-scrollbar-thumb:hover { background: var(--blue-500); }

/* ── Divider ─────────────────────────────────────── */
hr { border-color: var(--border-light) !important; margin: 1rem 0 !important; }

/* ── Footer ──────────────────────────────────────── */
.main-footer {
  text-align: center;
  padding: 2rem 1rem 1.5rem;
  font-size: 0.75rem;
  color: var(--text-4);
  border-top: 1px solid var(--border-light);
  margin-top: 4rem;
  font-weight: 400;
}
.main-footer a { color: var(--blue-600); text-decoration: none; font-weight: 500; }
.main-footer a:hover { text-decoration: underline; }

/* ── Spinner ─────────────────────────────────────── */
[data-testid="stSpinner"] > div {
  border-top-color: var(--blue-600) !important;
}

/* ── Toggle ──────────────────────────────────────── */
[data-testid="stToggle"] > div[data-checked="true"] {
  background: var(--blue-600) !important;
}

/* ── Animation ───────────────────────────────────── */
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(12px); }
  to   { opacity: 1; transform: translateY(0); }
}

/* ── Hide Streamlit chrome ───────────────────────── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stDecoration"] { display: none; }
.stDeployButton { display: none; }

/* ── Ghost container fix ─────────────────────────── */
/* The empty Streamlit block above input panel */
.main .block-container > div > div > div:empty,
.stMarkdown:empty { display: none !important; }

/* Remove default Streamlit top-padding that creates gap */
.main .block-container {
  padding-top: 1rem !important;
  max-width: 860px !important;
}

/* ── Input panel wrapper ─────────────────────────── */
.input-panel {
  margin-top: 0 !important;
}

/* ── Stats metric box ────────────────────────────── */
[data-testid="stMetric"] {
  background: var(--gray-50);
  border: 1px solid var(--border-light);
  border-radius: var(--radius-md);
  padding: 0.6rem 0.75rem !important;
}

/* ── Sidebar button (history) ────────────────────── */
[data-testid="stSidebar"] .stButton > button {
  background: var(--gray-50) !important;
  border: 1px solid var(--border-light) !important;
  color: var(--text-2) !important;
  font-size: 0.78rem !important;
  font-weight: 400 !important;
  text-align: left !important;
  padding: 0.4rem 0.7rem !important;
  border-radius: var(--radius-sm) !important;
  width: 100% !important;
  box-shadow: none !important;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
[data-testid="stSidebar"] .stButton > button:hover {
  background: var(--blue-50) !important;
  border-color: var(--blue-500) !important;
  color: var(--blue-600) !important;
  transform: none !important;
}

/* Clear history button */
[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
  color: var(--rose-500) !important;
  border-color: #fecdd3 !important;
  background: var(--rose-50) !important;
}

/* ── Analyse button centered ─────────────────────── */
.analyse-wrap {
  display: flex;
  justify-content: center;
  margin: 1.5rem 0 0.5rem;
}

/* ── Max width & no top gap ─────────────────────── */
.main .block-container {
  padding-top: 0.5rem !important;
  padding-bottom: 2rem !important;
  max-width: 900px !important;
}

/* ── st.container border override ───────────────── */
[data-testid="stVerticalBlockBorderWrapper"] {
  border: 1px solid var(--border-light) !important;
  border-radius: var(--radius-xl) !important;
  padding: 1.25rem !important;
  background: var(--surface) !important;
  box-shadow: var(--shadow-md) !important;
}
[data-testid="stVerticalBlockBorderWrapper"]:focus-within {
  border-color: var(--border-focus) !important;
  box-shadow: var(--shadow-lg), 0 0 0 3px rgba(59,130,246,0.08) !important;
}

/* ── Compare doc label ───────────────────────────── */
.compare-doc-label {
  font-family: 'Plus Jakarta Sans', sans-serif !important;
  font-size: 0.78rem !important;
  font-weight: 700 !important;
  color: var(--text-3) !important;
  letter-spacing: 0.06em !important;
  text-transform: uppercase !important;
  margin-bottom: 0.75rem !important;
}

/* ── Analyse button centre ───────────────────────── */
div[data-testid="column"]:has(#analyse_btn) {
  display: flex;
  justify-content: center;
}

/* ── Word count caption ──────────────────────────── */
.stCaption {
  color: var(--text-4) !important;
  font-size: 0.76rem !important;
}

/* ── Warning box ─────────────────────────────────── */
.stWarning > div {
  background: var(--amber-50) !important;
  border: 1px solid #fde68a !important;
  border-left: 3px solid var(--amber-500) !important;
  border-radius: var(--radius-md) !important;
  color: #78350f !important;
}

/* ── Selectbox label hidden ──────────────────────── */
.stSelectbox label { display: none !important; }

/* ── Toggle label ────────────────────────────────── */
[data-testid="stToggle"] label {
  font-size: 0.85rem !important;
  font-weight: 500 !important;
  color: var(--text-2) !important;
}

/* ── Metric boxes in sidebar ─────────────────────── */
[data-testid="stSidebar"] [data-testid="stMetric"] {
  background: var(--gray-50) !important;
  border: 1px solid var(--border-light) !important;
  border-radius: var(--radius-md) !important;
  padding: 0.5rem 0.6rem !important;
}
[data-testid="stSidebar"] [data-testid="stMetricValue"] {
  font-size: 1.3rem !important;
}

</style>
"""
