from django.urls import path
from .views import *
from . import views

urlpatterns = [
    path("kurs", KursView.as_view()),
    path("sertifikat",SertifikatView.as_view()),
    path("students/", StudentView.as_view()),
    path('Rabochie/', RabochieViewSet.as_view()),
    path('api/student/', views.create_student_request, name='create_student'),
    path('api/job/', views.create_job_request, name='create_job'),
    path('api/contacts/', views.get_contact_info, name='get_contacts'),
]
