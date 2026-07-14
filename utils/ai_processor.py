# utils/ai_processor.py – Content Intelligence Studio
from __future__ import annotations
import json, os, re, time

from google import genai
from google.genai import types

_api_key = os.getenv("GOOGLE_API_KEY", "")
_client  = genai.Client(api_key=_api_key) if _api_key else None

# Model priority: try flash first, fall back to flash-8b (lower quota usage)
_MODELS = ["gemini-2.0-flash", "gemini-1.5-flash", "gemini-1.5-flash-8b"]

_LENGTH_GUIDE = {
    "Concise":       "Keep each section very brief — 1–2 sentences or 2–3 bullet points max.",
    "Detailed":      "Provide moderate depth — 3–5 sentences or 4–6 bullet points per section.",
    "Comprehensive": "Be thorough — 6–10 sentences or 7–10 bullet points per section.",
}

_PROMPT = """You are an expert content analyst. Analyse the text below and return ONLY a valid JSON object — no markdown, no code fences, no explanation.

Required keys:
{{
  "summary":   "<2-5 sentence executive summary>",
  "takeaways": ["point 1", "point 2", "point 3"],
  "insights":  ["insight 1", "insight 2", "insight 3"],
  "themes":    ["theme 1", "theme 2", "theme 3"],
  "sentiment": "<Positive | Neutral | Negative | Mixed>",
  "tone":      "<e.g. Informative, Persuasive, Analytical, Conversational>",
  "tags":      ["tag1", "tag2", "tag3"]
}}

Length guidance: {length_guide}

--- TEXT ---
{text}
--- END ---"""


def analyze_content(text: str, response_length: str = "Detailed") -> dict | None:
    if not _client:
        return _error("GOOGLE_API_KEY not set in .env file.")

    # Trim to avoid token limit
    max_chars = 40_000
    if len(text) > max_chars:
        text = text[:max_chars] + "\n\n[Content truncated]"

    prompt = _PROMPT.format(
        length_guide=_LENGTH_GUIDE.get(response_length, _LENGTH_GUIDE["Detailed"]),
        text=text,
    )

    last_err = ""
    for model in _MODELS:
        try:
            resp = _client.models.generate_content(
                model=model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.4,
                    max_output_tokens=1500,
                ),
            )
            raw = resp.text.strip()
            raw = re.sub(r"^```[a-z]*\n?", "", raw)
            raw = re.sub(r"\n?```$", "", raw).strip()
            return _validate(json.loads(raw))

        except Exception as e:
            last_err = str(e)
            # If quota exhausted on this model, try next
            if "429" in last_err or "RESOURCE_EXHAUSTED" in last_err:
                time.sleep(1)
                continue
            # For other errors, no point retrying different model
            break

    # All models failed — give a clean error
    if "429" in last_err or "RESOURCE_EXHAUSTED" in last_err:
        return _error(
            "QUOTA_EXCEEDED",
            "Free tier quota exhausted. Wait ~1 minute and try again, "
            "or get a new API key from aistudio.google.com"
        )
    return _error(last_err)


def _validate(data: dict) -> dict:
    defaults = {
        "summary": "No summary available.",
        "takeaways": [], "insights": [], "themes": [],
        "sentiment": "Neutral", "tone": "Informative", "tags": [],
    }
    for k, v in defaults.items():
        if k not in data or not data[k]:
            data[k] = v
        if isinstance(v, list) and not isinstance(data[k], list):
            data[k] = [str(data[k])]
    return data


def _error(msg: str, friendly: str = "") -> dict:
    return {
        "summary": friendly or f"Analysis failed: {msg[:200]}",
        "_error_code": msg,
        "takeaways": ["Check your API key and try again."] if not friendly else
                     ["Wait 1 minute then click Analyse Now again.",
                      "Or get a new free API key at aistudio.google.com"],
        "insights": [], "themes": [],
        "sentiment": "Neutral", "tone": "Error", "tags": ["error"],
    }
