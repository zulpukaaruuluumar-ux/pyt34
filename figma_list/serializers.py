from rest_framework import serializers
from .models import *

class KursSerializers(serializers.ModelSerializer):
    class Meta:
        model = Kurs
        fields = '__all__'

class SertifikatSerializers(serializers.ModelSerializer):
    class Meta:
        model = Sertifikat
        fields = "__all__"

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['name', 'age', 'study_start', 'surname', 'study_end', 'category']

class RabochieSerializer(serializers.ModelSerializer):
    job_name = serializers.CharField(source='job.name', read_only=True)  # Курс атын көрсөтүү үчүн

    class Meta:
        model = Rabochie
        fields = [
            'id',
            'name',
            'surname',
            'age',
            'job',        # ForeignKey — ID менен иштейт
            'job_name',   # Курс атын текст түрүндө көрсөтөт
            'start_date',
            'salary',
        ]








# from rest_framework import serializers
# from .models import StudentRequest, JobRequest, ContactInfo

class StudentRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dla_Student
        fields = 'all'

class JobRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = Dla_Rabochih
        fields = 'all'

class ContactInfoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Obr_svaz
        fields = '__all__'