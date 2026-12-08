"""مولّد تلقائياً — مكتبة mcp_observer لـ APL.

مكتبة mcp_observer للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcp_observer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCP_OBSERVER_FUNCS = {
    "مكب_وبسيرفير_غلاف_إنشاء_اسينك_غلاف": "mcp_observer.wrapper.create_async_wrapper",
    "مكب_وبسيرفير_غلاف_إنشاء_اسينك_نوث_غلاف": "mcp_observer.wrapper.create_async_noauth_wrapper",
    "مكب_وبسيرفير_غلاف_إنشاء_تزامن_غلاف": "mcp_observer.wrapper.create_sync_wrapper",
    "مكب_وبسيرفير_غلاف_إنشاء_تزامن_نوث_غلاف": "mcp_observer.wrapper.create_sync_noauth_wrapper",
    "مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير": "mcp_observer.observer.MCPObserver",
    "مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير_تراك": "mcp_observer.observer.MCPObserver.track",
    "مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير_تراك_نوث": "mcp_observer.observer.MCPObserver.track_noauth",
    "مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير_ريكورد_استدعاء": "mcp_observer.observer.MCPObserver.record_call",
    "مكب_وبسيرفير_وبسيرفير_تراك_ينبوتس": "mcp_observer.observer.track_inputs",
}

MCP_OBSERVER_CONSTS = {
    "مكب_وبسيرفير_سيرفيك_NAME": "mcp_observer.SERVICE_NAME",
    "مكب_وبسيرفير_سيرفيك_فيرسيون": "mcp_observer.SERVICE_VERSION",
    "مكب_وبسيرفير_غلاف_OTEL_افيلابل": "mcp_observer.wrapper.OTEL_AVAILABLE",
    "مكب_وبسيرفير_وبسيرفير_سيرفيك_NAME": "mcp_observer.observer.SERVICE_NAME",
    "مكب_وبسيرفير_وبسيرفير_سيرفيك_فيرسيون": "mcp_observer.observer.SERVICE_VERSION",
}

IMPORT_MODULES = ['mcp_observer', 'mcp_observer.observer', 'mcp_observer.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:mcp_observer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCP_OBSERVER_HELP = [
    "# mcp_observer - مكتبة mcp_observer للغة APL",
]

_MCP_OBSERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcp_observer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCP_OBSERVER_CONSTS:
        return MCP_OBSERVER_CONSTS[word]
    if word in MCP_OBSERVER_FUNCS:
        return MCP_OBSERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCP_OBSERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCP_OBSERVER_TOKEN.sub(_mcp_observer_replace, text)
