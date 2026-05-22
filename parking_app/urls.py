from django.urls import path
from . import views

app_name = 'parking_app'

urlpatterns = [
    path('', views.home, name='home'),
    path('logs/', views.logs, name='logs'),
    path('predictions/', views.predictions, name='predictions'),
    path('alerts/', views.alerts_view, name='alerts'),
    path('smart-analytics/', views.smart_analytics, name='smart_analytics'),
    path('api/toggle-gate/', views.toggle_gate, name='toggle_gate'),
    path('api/resolve-alert/<int:alert_id>/', views.resolve_alert, name='resolve_alert'),
    path('api/update-slot/', views.update_slot, name='update_slot'),
    path('api/dashboard-data/', views.dashboard_data, name='dashboard_data'),
    path('api/sensor-heartbeat/', views.sensor_heartbeat, name='sensor_heartbeat'),
]

