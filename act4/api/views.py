from datetime import datetime
from django.http import JsonResponse

def command_telemetry(request):
    payload = {
        "system_status": "ONLINE",
        "active_nodes": 8,
        "cpu_load_percent": 34.5,
        "security_level": "NORMAL",
        "last_checked": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    return JsonResponse(payload)