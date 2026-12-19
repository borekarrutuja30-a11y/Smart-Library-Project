from django import forms
from app.models import student,Book

class StudentForm(forms.ModelForm):
    class Meta:
        model=student
        fields="__all__"

class BookForm(forms.ModelForm):
    class Meta:
        model=Book
        fields="__all__"