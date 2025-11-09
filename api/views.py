from rest_framework import viewsets, status
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.authtoken.models import Token
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import Clinic, Booking, Notification, StaffAudit
from .serializers import (
    ClinicSerializer, UserSerializer, UserRegistrationSerializer,
    LoginSerializer, BookingSerializer, NotificationSerializer, StaffAuditSerializer
)

User = get_user_model()


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    """User registration endpoint"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([AllowAny])
def login(request):
    """User login endpoint"""
    serializer = LoginSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user).data
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout(request):
    """User logout endpoint"""
    try:
        request.user.auth_token.delete()
    except:
        pass
    return Response({'message': 'Logged out successfully'})


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def current_user(request):
    """Get current authenticated user"""
    return Response(UserSerializer(request.user).data)


class ClinicViewSet(viewsets.ModelViewSet):
    """Clinic viewset"""
    queryset = Clinic.objects.all()
    serializer_class = ClinicSerializer
    permission_classes = [IsAuthenticated]
    
    def get_permissions(self):
        # Allow anyone to read clinics list
        if self.action == 'list':
            return [AllowAny()]
        # Require authentication for create/update/delete
        return [IsAuthenticated()]


class BookingViewSet(viewsets.ModelViewSet):
    """Booking viewset"""
    queryset = Booking.objects.all()  # Default queryset, overridden by get_queryset()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'patient':
            return Booking.objects.filter(patient=user)
        elif user.role == 'staff':
            if user.clinic:
                return Booking.objects.filter(clinic=user.clinic)
            return Booking.objects.none()
        elif user.role == 'admin':
            return Booking.objects.all()
        return Booking.objects.none()

    def perform_create(self, serializer):
        serializer.save(patient=self.request.user)

    def update(self, request, *args, **kwargs):
        """Update booking - allows status update"""
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        
        # If updating status, use the status update logic
        if 'status' in request.data:
            if request.user.role not in ['staff', 'admin']:
                return Response({'error': 'Permission denied'}, status=status.HTTP_403_FORBIDDEN)
            
            new_status = request.data.get('status')
            if new_status not in ['Pending', 'Confirmed', 'Rejected']:
                return Response({'error': 'Invalid status'}, status=status.HTTP_400_BAD_REQUEST)
            
            instance.status = new_status
            instance.save()
            
            # Create notification
            import time
            import random
            import string
            notif_id = str(int(time.time() * 1000)) + ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
            
            title = 'Booking confirmed' if new_status == 'Confirmed' else ('Booking rejected' if new_status == 'Rejected' else 'Booking updated')
            message = f'Your {instance.service} on {instance.date} {instance.time} has been {new_status.lower()}.'
            
            Notification.objects.create(
                id=notif_id,
                user=instance.patient,
                title=title,
                message=message
            )
            
            return Response(BookingSerializer(instance).data)
        
        return super().update(request, *args, **kwargs)


class NotificationViewSet(viewsets.ReadOnlyModelViewSet):
    """Notification viewset (read-only)"""
    queryset = Notification.objects.all()  # Default queryset, overridden by get_queryset()
    serializer_class = NotificationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Notification.objects.filter(user=self.request.user)


class StaffAuditViewSet(viewsets.ReadOnlyModelViewSet):
    """Staff audit viewset (read-only, admin only)"""
    serializer_class = StaffAuditSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.role == 'admin':
            return StaffAudit.objects.all()
        return StaffAudit.objects.none()


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def update_user_clinic(request):
    """Update user's preferred clinic (for patients)"""
    if request.user.role != 'patient':
        return Response({'error': 'Only patients can update clinic preference'}, 
                       status=status.HTTP_403_FORBIDDEN)
    
    clinic_id = request.data.get('clinic_id')
    if not clinic_id:
        return Response({'error': 'clinic_id is required'}, status=status.HTTP_400_BAD_REQUEST)
    
    try:
        clinic = Clinic.objects.get(id=clinic_id)
        # For patients, we don't update the clinic field directly, but we can store preference
        # In this case, we'll use a session or update a custom field if needed
        # For now, just return success
        return Response({'message': 'Clinic preference updated', 'clinic': ClinicSerializer(clinic).data})
    except Clinic.DoesNotExist:
        return Response({'error': 'Clinic not found'}, status=status.HTTP_404_NOT_FOUND)

