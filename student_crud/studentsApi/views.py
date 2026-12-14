from rest_framework import viewsets

from .models import StudentEntity
from .serializers import StudentSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = StudentEntity.objects.all()
    serializer_class = StudentSerializer
