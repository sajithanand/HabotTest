from rest_framework import viewsets, filters
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Employee
from .serializers import EmployeeSerializer

class EmployeeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for viewing and editing employee instances.
    Includes built-in:
    - POST /api/employees/ (Create)
    - GET /api/employees/ (List + Pagination)
    - GET /api/employees/{id}/ (Retrieve)
    - PUT /api/employees/{id}/ (Update)
    - DELETE /api/employees/{id}/ (Delete)
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    
    # Requirement: Token-based authentication
    permission_classes = [IsAuthenticated]
    
    # Requirement: Filtering & Search
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['department', 'role']  
    search_fields = ['name', 'email']