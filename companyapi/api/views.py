from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from api.models import Company , Employee
from api.serializers import CompanySerializer , EmployeeSerializer

# Create your views here.

# We can also make function based views

# REST Framework provides a modelviewset class that provides the implementation for CRUD operations by default.
# We can use this class to create our API views.

class CompanyViewSet(viewsets. ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializer

    # For making a custom url , let's say we want to get all the employees of a company, we can create a custom action in our viewset.
    # companies/{id}/employees/  --> this url will return all the employees of a company with the given id.
    @action(detail=True,methods=['get'])
    def employees(self,request, pk=None):
        company=Company.objects.get(pk=pk)
        emp=Employee.objects.filter(company=company)
        emps_serializer=EmployeeSerializer(emp,many=True,context={'request':request})
        return Response(emps_serializer.data)

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer