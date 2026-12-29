Last updated: 2026-12-08

# مكتبة mcp_observer للغة APL

مكتبة mcp_observer للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mcp_observer`.

## التثبيت

```
عمار مكتبة تحميل mcp_observer
```

أو من داخل مشروعك:

```apl
استورد mcp_observer
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mcp_observer`، فلازم تكون متسطبة:

```
pip install mcp-observer
```

## الكلمات اللي بتضيفها

**14 عنصراً عربياً** (الدوال: 9، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مكب_وبسيرفير_غلاف_إنشاء_اسينك_غلاف` | `mcp_observer.wrapper.create_async_wrapper` | دالة |
| `مكب_وبسيرفير_غلاف_إنشاء_اسينك_نوث_غلاف` | `mcp_observer.wrapper.create_async_noauth_wrapper` | دالة |
| `مكب_وبسيرفير_غلاف_إنشاء_تزامن_غلاف` | `mcp_observer.wrapper.create_sync_wrapper` | دالة |
| `مكب_وبسيرفير_غلاف_إنشاء_تزامن_نوث_غلاف` | `mcp_observer.wrapper.create_sync_noauth_wrapper` | دالة |
| `مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير` | `mcp_observer.observer.MCPObserver` | دالة |
| `مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير_تراك` | `mcp_observer.observer.MCPObserver.track` | دالة |
| `مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير_تراك_نوث` | `mcp_observer.observer.MCPObserver.track_noauth` | دالة |
| `مكب_وبسيرفير_وبسيرفير_MCP_وبسيرفير_ريكورد_استدعاء` | `mcp_observer.observer.MCPObserver.record_call` | دالة |
| `مكب_وبسيرفير_وبسيرفير_تراك_ينبوتس` | `mcp_observer.observer.track_inputs` | دالة |
| `مكب_وبسيرفير_سيرفيك_NAME` | `mcp_observer.SERVICE_NAME` | ثابت |
| `مكب_وبسيرفير_سيرفيك_فيرسيون` | `mcp_observer.SERVICE_VERSION` | ثابت |
| `مكب_وبسيرفير_غلاف_OTEL_افيلابل` | `mcp_observer.wrapper.OTEL_AVAILABLE` | ثابت |
| `مكب_وبسيرفير_وبسيرفير_سيرفيك_NAME` | `mcp_observer.observer.SERVICE_NAME` | ثابت |
| `مكب_وبسيرفير_وبسيرفير_سيرفيك_فيرسيون` | `mcp_observer.observer.SERVICE_VERSION` | ثابت |
