from django.contrib import admin
from app.models import student,Book
# Register your models here.
@admin.register(student)
class StudentAdmin(admin.ModelAdmin):
    list_display=["roll","name","email"]

@admin.register(Book)    
class bookAdmin(admin.ModelAdmin):
    list_display=["title","author","available_copies"]

