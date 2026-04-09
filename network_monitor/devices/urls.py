from django.urls import path
from .views import DeviceListView, RegisterDeviceView

urlpatterns = [
    path("devices/", DeviceListView.as_view()),
    path("register/", RegisterDeviceView.as_view()),
]
