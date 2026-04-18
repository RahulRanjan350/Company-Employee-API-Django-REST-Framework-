from rest_framework import viewsets, generics
from rest_framework.permissions import IsAuthenticated
from .models import Company, Employee
from .serializers import CompanySerializer, EmployeeSerializer, RegisterSerializer
from django.contrib.auth.models import User

# Company API
class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer
    permission_classes = [IsAuthenticated]

# Employee API
class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]

# Register API
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
