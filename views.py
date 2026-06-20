from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import DeviceData, Alert
from datetime import datetime

device_timestamps = {}
THRESHOLD = 90


@api_view(['POST'])
def device_data(request):

    device_id = request.data.get("device_id")

    if not device_id:
        return Response({"message": "device_id required"}, status=400)

    device_timestamps[device_id] = datetime.now()

    alert = "NORMAL"

    DeviceData.objects.create(
        device_id=device_id,
        alert=alert
    )

    return Response({
        "device_id": device_id,
        "timestamp": device_timestamps[device_id],
        "alert": alert
    })


@api_view(["POST"])
def receive_data(request):

    device_id = request.data.get("device_id")
    temperature = (request.data.get("temperature") or {}).get("value")

    if device_id is None or temperature is None:
        return Response({"error": "Invalid data"}, status=400)

    if temperature > THRESHOLD:

        Alert.objects.create(
            device_id=device_id,
            temperature=temperature,
            status="Threshold Violated"
        )

        return Response({"message": "Alert Generated"})

    return Response({"message": "Temperature Normal"})


@api_view(["GET"])
def get_alerts(request):

    alerts = Alert.objects.all()

    return Response([
        {
            "device_id": a.device_id,
            "temperature": a.temperature,
            "status": a.status,
            "time": a.created_at
        }
        for a in alerts
    ]);

@api_view(["DELETE"])
def delete_alert(request, alert_id):

    try:
        alert = Alert.objects.get(id=alert_id)
        alert.delete()
        return Response({"message": "Deleted successfully"})
    except Alert.DoesNotExist:
        return Response({"error": "Alert not found"}, status=404)