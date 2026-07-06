from django.urls import path, include
from . import views
from django.contrib.auth import views as auth_views
from django.contrib import admin
from parking_app import views
from django.contrib.auth.views import LogoutView 
from .views import unread_alert_count

app_name = 'parking_app'

urlpatterns = [
    path('', views.home, name='home'),
    path('logs/', views.logs, name='logs'),
    path('predictions/', views.predictions, name='predictions'),
    path('alerts/', views.alerts_view, name='alerts'),
    path('api/unread-alert-count/',unread_alert_count,name='unread_alert_count'),
    path('approve-facility/<int:alert_id>/',views.approve_facility,name='approve_facility'),
    path('deny-facility/<int:facility_id>/',views.deny_facility,name='deny_facility'),
    path('smart-analytics/', views.smart_analytics, name='smart_analytics'),
    path('api/toggle-gate/', views.toggle_gate, name='toggle_gate'),
    path('api/resolve-alert/<int:alert_id>/', views.resolve_alert, name='resolve_alert'),
    path('api/update-slot/', views.update_slot, name='update_slot'),
    path('api/dashboard-data/', views.dashboard_data, name='dashboard_data'),
    path('api/sensor-heartbeat/', views.sensor_heartbeat, name='sensor_heartbeat'),
    path('api/facilities/', views.facilities_api, name='facilities_api'),
    path('api/facilities/<int:facility_id>/',views.facility_details_api,name='facility_details_api'),
    path('api/manager/login/',views.manager_login_api,name='manager_login_api'),
    path('api/register-facility/',views.register_facility_api,name='register_facility_api'),
    path('api/manager-facilities/<int:manager_id>/',views.manager_facilities_api,name='manager_facilities_api'),
    path('api/pending-facilities/',views.pending_facilities_api,name='pending_facilities_api'),
    path('api/approve-facility/<int:facility_id>/',views.approve_facility_api,name='approve_facility_api'),
    path('api/approved-facilities/',views.approved_facilities_api,name='approved_facilities_api'),
    path('api/reverse-geocode/',views.reverse_geocode,name='reverse_geocode'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('dashboard/', views.home, name='dashboard'),
    path('accounts/logout/', LogoutView.as_view(next_page='login'), name='logout'),
    path('admin/', admin.site.urls),
]

