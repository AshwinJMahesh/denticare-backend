from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'clinics', views.ClinicViewSet)
router.register(r'bookings', views.BookingViewSet, basename='booking')
router.register(r'notifications', views.NotificationViewSet, basename='notification')
router.register(r'staff-audit', views.StaffAuditViewSet, basename='staffaudit')

urlpatterns = [
    path('auth/register/', views.register, name='register'),
    path('auth/login/', views.login, name='login'),
    path('auth/logout/', views.logout, name='logout'),
    path('auth/me/', views.current_user, name='current_user'),
    path('auth/update-clinic/', views.update_user_clinic, name='update_clinic'),
    path('', include(router.urls)),
]



