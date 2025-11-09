#!/usr/bin/env python
"""
Script to set up the database with initial data.
Run this after migrations.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'denticare_backend.settings')
django.setup()

from api.models import Clinic, User
from django.contrib.auth import get_user_model

# Create default clinics
clinics = ['Downtown Dental', 'Riverside Smiles', 'Hillside Family Dental']
for name in clinics:
    Clinic.objects.get_or_create(name=name)
    print(f'Created/Found clinic: {name}')

# Create demo patient user (optional)
User = get_user_model()
if not User.objects.filter(username='patient').exists():
    user = User.objects.create_user(
        username='patient',
        password='demo',
        email='patient@demo.dev',
        first_name='Demo',
        last_name='Patient',
        role='patient'
    )
    print('Created demo patient user (username: patient, password: demo)')

print('Database setup completed!')



