from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Clinic, Booking, Notification, StaffAudit


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'role', 'clinic', 'is_active', 'date_joined')
    list_filter = ('role', 'is_active', 'clinic')
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Additional Info', {'fields': ('role', 'clinic', 'staff_code')}),
    )
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Additional Info', {'fields': ('role', 'clinic', 'staff_code', 'email')}),
    )


@admin.register(Clinic)
class ClinicAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')
    search_fields = ('name',)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('id', 'patient', 'clinic', 'service', 'date', 'time', 'status', 'created_at')
    list_filter = ('status', 'clinic', 'date')
    search_fields = ('patient__username', 'patient__email', 'service')
    readonly_fields = ('id', 'created_at', 'updated_at')


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'title', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'title', 'message')
    readonly_fields = ('id', 'created_at')


@admin.register(StaffAudit)
class StaffAuditAdmin(admin.ModelAdmin):
    list_display = ('username', 'staff_code', 'name', 'clinic', 'created_at')
    list_filter = ('clinic', 'role', 'created_at')
    search_fields = ('username', 'name', 'email', 'staff_code')
    readonly_fields = ('created_at',)



