"""Safe source-link helpers for Blender AI Assistant UI.

This module has no Blender dependency so URL validation and source metadata can
be unit-tested outside Blender.
"""

from __future__ import annotations

import re
from urllib.parse import urlsplit

MAX_SOURCES = 10
MAX_URL_LENGTH = 2048


def is_safe_https_url(value: object) -> bool:
    """Return True only for absolute HTTPS URLs without embedded credentials."""
    if not isinstance(value, str):
        return False
    value = value.strip()
    if not value or len(value) > MAX_URL_LENGTH:
        return False
    if "\\" in value or any(ord(char) < 32 or ord(char) == 127 for char in value):
        return False
    try:
        parsed = urlsplit(value)
        return (
            parsed.scheme.lower() == "https"
            and bool(parsed.hostname)
            and parsed.username is None
            and parsed.password is None
            and not any(char.isspace() for char in value)
        )
    except (TypeError, ValueError):
        return False


def normalize_sources(sources: object) -> list[dict]:
    """Normalize retrieved source records before persisting them in Blender."""
    if not isinstance(sources, list):
        return []

    normalized = []
    seen = set()
    for source in sources[:MAX_SOURCES]:
        if not isinstance(source, dict):
            continue

        ref = str(source.get("ref") or "").strip()[:16]
        if not re.fullmatch(r"S\d{1,3}", ref):
            continue

        title = str(source.get("title") or "Локальний документ").strip()
        title = title[:180] or "Локальний документ"
        url_value = source.get("url") or ""
        url = url_value.strip() if isinstance(url_value, str) else ""
        if not is_safe_https_url(url):
            url = ""
        product_url_value = source.get("product_url") or ""
        product_url = product_url_value.strip() if isinstance(product_url_value, str) else ""
        if not is_safe_https_url(product_url):
            product_url = ""

        file_value = source.get("file") or ""
        file_path = str(file_value).strip()[:2048]
        version = str(source.get("version") or "").strip()[:120]
        module = str(source.get("module") or "").strip().upper()[:20]
        checked_at = str(source.get("checked_at") or "").strip()[:32]
        source_updated_at = str(source.get("source_updated_at") or "").strip()[:64]
        product_id = str(source.get("product_id") or "").strip().lower()[:80]
        tool_kind = str(source.get("tool_kind") or "").strip().lower()[:40]
        if tool_kind not in {"ai_service", "ai_model", "ai_blender_addon", "traditional_software", "automated_tool", "blender_addon", "integration_bridge", "api_plugin"}:
            tool_kind = ""
        capabilities_value = source.get("capabilities") or []
        if isinstance(capabilities_value, str):
            capabilities = [x.strip().lower() for x in re.split(r"[,;|\s]+", capabilities_value) if x.strip()]
        elif isinstance(capabilities_value, (list, tuple, set)):
            capabilities = [str(x).strip().lower() for x in capabilities_value if str(x).strip()]
        else:
            capabilities = []
        capabilities = capabilities[:8]
        if module not in {"LEARNING", "ERROR", "TOOLS", "WORKFLOW"}:
            module = ""
        identity = (ref, title, url, file_path)
        if identity in seen:
            continue
        seen.add(identity)
        normalized.append({
            "ref": ref,
            "title": title,
            "url": url,
            "product_url": product_url,
            "file": file_path,
            "version": version,
            "module": module,
            "checked_at": checked_at,
            "source_updated_at": source_updated_at,
            "product_id": product_id,
            "tool_kind": tool_kind,
            "capabilities": capabilities,
        })
    return normalized


def filter_cited_sources(response_text: object, sources: object) -> list[dict]:
    """Return only retrieved sources explicitly cited in the final answer.

    The model receives stable [S#] markers from the retrieval context. A source
    card is shown only when the final answer actually references that marker;
    this prevents unrelated top-k results from appearing as supporting links.
    """
    text = response_text if isinstance(response_text, str) else ""
    cited = set()
    for bracket_content in re.findall(r"\[([^\]]{1,120})\]", text):
        cited.update(re.findall(r"\bS\d{1,3}\b", bracket_content))
    if not cited:
        return []
    return [source for source in normalize_sources(sources) if source.get("ref") in cited]
