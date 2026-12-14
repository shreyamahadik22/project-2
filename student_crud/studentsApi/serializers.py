from rest_framework import serializers


from .models import StudentEntity


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentEntity
        fields = ('id', 'name', 'email', 'course', 'age')