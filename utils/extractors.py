# utils/extractors.py – Content Intelligence Studio
from __future__ import annotations
import re
from typing import Union
import requests
from bs4 import BeautifulSoup

# Sentinel returned when YouTube transcript is unavailable so callers can
# distinguish "empty content" from "transcript blocked / unavailable".
YOUTUBE_UNAVAILABLE = "__YOUTUBE_UNAVAILABLE__"


def _is_youtube(url: str) -> bool:
    return bool(re.search(r"(youtube\.com|youtu\.be)", url))


def _get_video_id(url: str) -> str | None:
    for pat in [
        r"(?:v=)([A-Za-z0-9_-]{11})",
        r"youtu\.be/([A-Za-z0-9_-]{11})",
        r"shorts/([A-Za-z0-9_-]{11})",
        r"embed/([A-Za-z0-9_-]{11})",
    ]:
        m = re.search(pat, url)
        if m:
            return m.group(1)
    return None


def _extract_youtube_via_api(vid_id: str) -> str:
    """Try youtube-transcript-api (works without VPN on most IPs)."""
    try:
        from youtube_transcript_api import (
            YouTubeTranscriptApi,
            TranscriptsDisabled,
            NoTranscriptFound,
            VideoUnavailable,
        )
        try:
            t = YouTubeTranscriptApi.get_transcript(
                vid_id, languages=["en", "en-US", "en-GB"]
            )
            return " ".join(s["text"] for s in t)
        except Exception:
            pass
        try:
            for t in YouTubeTranscriptApi.list_transcripts(vid_id):
                try:
                    return " ".join(s["text"] for s in t.fetch())
                except Exception:
                    continue
        except (TranscriptsDisabled, VideoUnavailable, NoTranscriptFound):
            return ""
    except ImportError:
        pass
    return ""


def _extract_youtube_via_ytdlp(url: str) -> str:
    """
    Fallback: use yt-dlp to download auto-subtitles / manual captions.
    Works even when youtube-transcript-api is blocked (different IP path).
    Install with:  pip install yt-dlp
    """
    try:
        import yt_dlp  # noqa: F401
        import tempfile, os, glob

        opts = {
            "skip_download": True,
            "writeautomaticsub": True,
            "writesubtitles": True,
            "subtitleslangs": ["en", "en-US"],
            "subtitlesformat": "vtt",
            "quiet": True,
            "no_warnings": True,
            "outtmpl": os.path.join(tempfile.gettempdir(), "yt_sub_%(id)s"),
        }
        with yt_dlp.YoutubeDL(opts) as ydl:
            ydl.download([url])

        pattern = os.path.join(tempfile.gettempdir(), "yt_sub_*.vtt")
        files = glob.glob(pattern)
        if not files:
            return ""

        text_parts = []
        for fpath in files:
            with open(fpath, encoding="utf-8", errors="replace") as f:
                vtt = f.read()
            lines = vtt.splitlines()
            for line in lines:
                line = line.strip()
                if (
                    line
                    and not line.startswith("WEBVTT")
                    and not line.startswith("NOTE")
                    and "-->" not in line
                    and not re.match(r"^\d+$", line)
                ):
                    clean = re.sub(r"<[^>]+>", "", line)
                    if clean:
                        text_parts.append(clean)
            try:
                os.remove(fpath)
            except OSError:
                pass

        return " ".join(text_parts)
    except Exception:
        return ""


def _extract_youtube(url: str) -> str:
    """
    Try transcript API first, then yt-dlp.
    Returns YOUTUBE_UNAVAILABLE sentinel if both fail.
    """
    vid_id = _get_video_id(url)
    if not vid_id:
        return YOUTUBE_UNAVAILABLE

    text = _extract_youtube_via_api(vid_id)
    if text and text.strip():
        return text

    text = _extract_youtube_via_ytdlp(url)
    if text and text.strip():
        return text

    return YOUTUBE_UNAVAILABLE


def _extract_url(url: str) -> str:
    for headers in [
        {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"
            ),
            "Accept": "text/html,application/xhtml+xml,*/*;q=0.8",
            "Accept-Language": "en-US,en;q=0.9",
        },
        {"User-Agent": "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"},
        {"User-Agent": "curl/8.1.2"},
    ]:
        try:
            r = requests.get(url, headers=headers, timeout=15, allow_redirects=True)
            r.raise_for_status()
            if "html" not in r.headers.get("content-type", ""):
                continue
            soup = BeautifulSoup(r.text, "html.parser")
            for tag in soup(
                ["script", "style", "nav", "footer", "header", "aside", "form", "noscript", "svg", "iframe"]
            ):
                tag.decompose()
            main = (
                soup.find("article")
                or soup.find("main")
                or soup.find(attrs={"role": "main"})
                or soup.find(id=re.compile(r"content|article|post|body|main", re.I))
                or soup.find(class_=re.compile(r"content|article|post|body|main", re.I))
                or soup.body
            )
            text = re.sub(
                r"\n{3,}", "\n\n", (main or soup).get_text(separator="\n", strip=True)
            ).strip()
            if len(text.split()) >= 20:
                return text
        except Exception:
            continue
    return ""


def _extract_pdf(file_obj) -> str:
    try:
        import PyPDF2
        file_obj.seek(0)
        reader = PyPDF2.PdfReader(file_obj)
        pages = [p.extract_text() or "" for p in reader.pages]
        text = "\n\n".join(p for p in pages if p.strip())
        if text.strip():
            return text
    except Exception:
        pass

    try:
        from pdfminer.high_level import extract_text as pdfminer_extract
        file_obj.seek(0)
        text = pdfminer_extract(file_obj)
        if text and text.strip():
            return text
    except Exception:
        pass

    try:
        file_obj.seek(0)
        raw = file_obj.read()
        streams = re.findall(rb"stream\r?\n(.*?)\r?\nendstream", raw, re.DOTALL)
        texts = []
        for s in streams:
            try:
                decoded = s.decode("latin-1", errors="ignore")
                words = re.findall(r'[A-Za-z][A-Za-z0-9 ,.!?;:\'"()\-]{3,}', decoded)
                if words:
                    texts.append(" ".join(words))
            except Exception:
                continue
        result = "\n".join(texts)
        if len(result.split()) > 10:
            return result
    except Exception:
        pass

    return ""


def _extract_docx(file_obj) -> str:
    try:
        from docx import Document
        doc = Document(file_obj)
        parts = [p.text for p in doc.paragraphs if p.text.strip()]
        for table in doc.tables:
            for row in table.rows:
                row_text = " | ".join(c.text.strip() for c in row.cells if c.text.strip())
                if row_text:
                    parts.append(row_text)
        return "\n\n".join(parts)
    except Exception:
        return ""


def _extract_txt(file_obj) -> str:
    try:
        file_obj.seek(0)
        return file_obj.read().decode("utf-8", errors="replace")
    except Exception:
        return ""


def extract_text(source: Union[str, object]) -> str:
    if isinstance(source, str):
        url = source.strip()
        return _extract_youtube(url) if _is_youtube(url) else _extract_url(url)
    name = getattr(source, "name", "").lower()
    if name.endswith(".pdf"):
        return _extract_pdf(source)
    if name.endswith(".docx"):
        return _extract_docx(source)
    return _extract_txt(source)
