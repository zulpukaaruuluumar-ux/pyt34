from django.shortcuts import render
from rest_framework import generics
from .serializers import *
from .models import *
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Dla_Student, Dla_Rabochih, Obr_svaz
from .serializers import StudentRequestSerializer, JobRequestSerializer, ContactInfoSerializer


class KursView(generics.ListAPIView):
    queryset = Kurs.objects.all()
    serializer_class = KursSerializers

class SertifikatView(generics.ListAPIView):
    queryset = Sertifikat.objects.all()
    serializer_class =  SertifikatSerializers

class StudentView(generics.ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class RabochieViewSet(generics.ListAPIView):
    queryset = Rabochie.objects.all()
    serializer_class = RabochieSerializer




# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from .models import StudentRequest, JobRequest, ContactInfo
# from .serializers import StudentRequestSerializer, JobRequestSerializer, ContactInfoSerializer

@api_view(['POST'])
def create_student_request(request):
    serializer = StudentRequestSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@api_view(['POST'])
def create_job_request(request):
    serializer = JobRequestSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=201)
    return Response(serializer.errors, status=400)

@api_view(['GET'])
def get_contact_info(request):
    contacts = Obr_svaz.objects.all()
    serializer = ContactInfoSerializer(contacts, many=True)
    return Response(serializer.data)

