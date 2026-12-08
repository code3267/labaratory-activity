
# JSON Payload Design Note

## Endpoint Overview

- **Endpoint URL:** `http://127.0.0.1:8000/api/telemetry/`
- **HTTP Method:** `GET`
- **Django App / View:** `api/views.py` -> `command_telemetry()`
- **Purpose:** Supplies real-time command center health metrics from the Django backend to the Tkinter desktop client.

## Response Payload Structure

```json
{
  "system_status": "ONLINE",
  "active_nodes": 8,
  "cpu_load_percent": 34.5,
  "security_level": "NORMAL",
  "last_checked": "2026-12-08 21:10:00"
}
```
