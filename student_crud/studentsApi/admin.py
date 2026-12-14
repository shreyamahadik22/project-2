from django.contrib import admin

from .models import StudentEntity


admin.site.register(StudentEntity)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'email', 'course', 'age')
    search_fields = ('name', 'email', 'course')
