from rest_framework import serializers
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from .models import User, Clinic, Booking, Notification, StaffAudit


class ClinicSerializer(serializers.ModelSerializer):
    class Meta:
        model = Clinic
        fields = ['id', 'name', 'created_at']


class UserSerializer(serializers.ModelSerializer):
    clinic_name = serializers.CharField(source='clinic.name', read_only=True)
    name = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'name', 'first_name', 'last_name', 'role', 
                  'clinic', 'clinic_name', 'staff_code', 'date_joined']
        read_only_fields = ['id', 'date_joined']
    
    def get_name(self, obj):
        """Return full name or username if name not available"""
        if obj.first_name or obj.last_name:
            return f"{obj.first_name} {obj.last_name}".strip()
        return obj.username


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password_confirm', 'first_name', 
                  'last_name', 'role', 'clinic', 'staff_code']
        extra_kwargs = {
            'email': {'required': False, 'allow_blank': True},
            'first_name': {'required': True},
            'staff_code': {'required': False, 'allow_blank': True},
        }

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({"password": "Password fields didn't match."})
        
        if attrs.get('role') == 'staff':
            if not attrs.get('clinic'):
                raise serializers.ValidationError({"clinic": "Clinic is required for staff users."})
            if not attrs.get('staff_code'):
                raise serializers.ValidationError({"staff_code": "Staff code is required for staff users."})
            # Validate staff code format
            import re
            if not re.match(r'^DEMP\d{2}$', attrs.get('staff_code', '')):
                raise serializers.ValidationError({"staff_code": "Staff code must be in format DEMP##."})
        else:
            attrs['clinic'] = None
            attrs['staff_code'] = None
            
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        password = validated_data.pop('password')
        user = User.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        
        # Create staff audit log if staff
        if user.role == 'staff':
            StaffAudit.objects.create(
                username=user.username,
                password=user.password,  # This is already hashed
                staff_code=user.staff_code,
                name=f"{user.first_name} {user.last_name}".strip() or user.username,
                email=user.email,
                clinic=user.clinic,
                role=user.role
            )
        
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField()
    role = serializers.CharField(required=False)
    clinic = serializers.CharField(required=False, allow_blank=True)

    def validate(self, attrs):
        username = attrs.get('username')
        password = attrs.get('password')
        role = attrs.get('role')
        clinic = attrs.get('clinic')

        if username and password:
            user = authenticate(request=self.context.get('request'),
                              username=username, password=password)
            if not user:
                raise serializers.ValidationError('Invalid username or password.')
            if not user.is_active:
                raise serializers.ValidationError('User account is disabled.')
            
            # Validate role
            if role and user.role != role:
                raise serializers.ValidationError(f'This account is registered as {user.role}. Please select that role.')
            
            # Validate clinic for staff
            if user.role == 'staff':
                if not clinic:
                    raise serializers.ValidationError('Clinic selection is required for staff users.')
                if user.clinic and user.clinic.name != clinic:
                    raise serializers.ValidationError(f'This staff account is registered for clinic "{user.clinic.name}". Please select that clinic.')
            
            attrs['user'] = user
        else:
            raise serializers.ValidationError('Must include "username" and "password".')

        return attrs


class BookingSerializer(serializers.ModelSerializer):
    patient_name = serializers.SerializerMethodField()
    patient_email = serializers.EmailField(source='patient.email', read_only=True)
    clinic_name = serializers.CharField(source='clinic.name', read_only=True)
    clinic = serializers.SerializerMethodField()  # Return clinic name as string for frontend compatibility
    createdAt = serializers.SerializerMethodField()
    updatedAt = serializers.SerializerMethodField()
    clinic_name_input = serializers.CharField(write_only=True, required=False)  # Accept clinic name as input
    
    class Meta:
        model = Booking
        fields = ['id', 'clinic', 'clinic_name_input', 'clinic_name', 'patient', 'patient_name', 'patient_email',
                  'service', 'date', 'time', 'notes', 'status', 'created_at', 'updated_at', 'createdAt', 'updatedAt']
        read_only_fields = ['id', 'patient', 'created_at', 'updated_at', 'clinic']
    
    def get_patient_name(self, obj):
        """Return patient's full name"""
        if obj.patient.first_name or obj.patient.last_name:
            return f"{obj.patient.first_name} {obj.patient.last_name}".strip()
        return obj.patient.username
    
    def get_clinic(self, obj):
        """Return clinic name as string"""
        return obj.clinic.name if obj.clinic else None
    
    def get_createdAt(self, obj):
        """Return timestamp in milliseconds for frontend compatibility"""
        return int(obj.created_at.timestamp() * 1000) if obj.created_at else None
    
    def get_updatedAt(self, obj):
        """Return timestamp in milliseconds for frontend compatibility"""
        return int(obj.updated_at.timestamp() * 1000) if obj.updated_at else None

    def create(self, validated_data):
        # Set patient from request user
        validated_data['patient'] = self.context['request'].user
        
        # Handle clinic - can be passed as name string via clinic_name_input
        clinic_name = validated_data.pop('clinic_name_input', None)
        if clinic_name:
            try:
                clinic = Clinic.objects.get(name=clinic_name)
                validated_data['clinic'] = clinic
            except Clinic.DoesNotExist:
                raise serializers.ValidationError({"clinic_name_input": "Clinic not found."})
        elif 'clinic' not in validated_data:
            raise serializers.ValidationError({"clinic": "Clinic is required."})
        
        # Generate ID
        import time
        import random
        import string
        booking_id = str(int(time.time() * 1000)) + ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        validated_data['id'] = booking_id
        return super().create(validated_data)
    
    def to_internal_value(self, data):
        # Allow clinic to be passed as name string - map it to clinic_name_input
        if 'clinic' in data and isinstance(data['clinic'], str) and not data['clinic'].isdigit():
            data = data.copy()
            data['clinic_name_input'] = data.pop('clinic')
        return super().to_internal_value(data)


class NotificationSerializer(serializers.ModelSerializer):
    userEmail = serializers.EmailField(source='user.email', read_only=True)
    createdAt = serializers.SerializerMethodField()
    
    class Meta:
        model = Notification
        fields = ['id', 'user', 'userEmail', 'title', 'message', 'created_at', 'createdAt']
        read_only_fields = ['id', 'user', 'created_at']
    
    def get_createdAt(self, obj):
        """Return timestamp in milliseconds for frontend compatibility"""
        return int(obj.created_at.timestamp() * 1000) if obj.created_at else None

    def create(self, validated_data):
        # Set user from request user or from validated_data
        if 'user' not in validated_data:
            validated_data['user'] = self.context['request'].user
        # Generate ID
        import time
        import random
        import string
        notif_id = str(int(time.time() * 1000)) + ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        validated_data['id'] = notif_id
        return super().create(validated_data)


class StaffAuditSerializer(serializers.ModelSerializer):
    clinic_name = serializers.CharField(source='clinic.name', read_only=True)
    
    class Meta:
        model = StaffAudit
        fields = ['id', 'username', 'password', 'staff_code', 'name', 'email', 
                  'clinic', 'clinic_name', 'role', 'created_at']
        read_only_fields = ['id', 'created_at']

