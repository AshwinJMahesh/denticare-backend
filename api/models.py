from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone


class User(AbstractUser):
    """Custom User model with role support"""
    ROLE_CHOICES = [
        ('patient', 'Patient'),
        ('staff', 'Staff'),
        ('admin', 'Admin'),
    ]
    
    email = models.EmailField(null=True, blank=True)  # Remove unique constraint to allow multiple nulls
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='patient')
    clinic = models.ForeignKey('Clinic', on_delete=models.SET_NULL, null=True, blank=True, related_name='staff_members')
    staff_code = models.CharField(max_length=10, null=True, blank=True, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.username} ({self.role})"


class Clinic(models.Model):
    """Clinic model"""
    name = models.CharField(max_length=200, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Booking(models.Model):
    """Booking/Consultation model"""
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Rejected', 'Rejected'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    clinic = models.ForeignKey(Clinic, on_delete=models.CASCADE, related_name='bookings')
    patient = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    service = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    notes = models.TextField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.patient.username} - {self.service} - {self.status}"


class Notification(models.Model):
    """Notification model"""
    id = models.CharField(max_length=50, primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.title}"


class StaffAudit(models.Model):
    """Staff account audit log"""
    username = models.CharField(max_length=150)
    password = models.CharField(max_length=128)  # Hashed password (for audit purposes)
    staff_code = models.CharField(max_length=10)
    name = models.CharField(max_length=200)
    email = models.EmailField(null=True, blank=True)
    clinic = models.ForeignKey(Clinic, on_delete=models.SET_NULL, null=True, blank=True)
    role = models.CharField(max_length=10, default='staff')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.username} - {self.clinic}"

