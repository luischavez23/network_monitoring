from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Device
from .serializer import DeviceSerializer
from .utils import get_location


class DeviceListView(ListAPIView):
    queryset = Device.objects.all()
    serializer_class = DeviceSerializer

class RegisterDeviceView(APIView):

    def post(self, request):
        data = request.data

        device, created = Device.objects.update_or_create(
            serial=data.get("serial"),
            defaults={
                "username": data.get("username"),
                "hostname": data.get("hostname"),
                "ip": data.get("ip"),
                "location": get_location(data.get("ip"))
            }
        )

        print("DATA RECIBIDA:", data)

        return Response({"status": "ok"})