from django.shortcuts import render,redirect
from .models import student, Book
from .forms import StudentForm, BookForm
# Create your views here.
def dashboard(request):
    return render(request,'dashboard.html')

def view_records(request):
    books = Book.objects.all()
    students = student.objects.all()
    return render(request, 'records.html',{'books':books, 'students':students})

def add_Book(request):
    form =BookForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('view_records')
    return render(request,'page.html',{'form': form, 'title': 'add Book'})
def add_student(request):
    form =StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('view_records')
    return render(request,'page.html',{'form': form, 'title': 'register student'})
def delete_book(request, id):
    Book.objects.get(id=id).delete()
    return redirect('view_records')

def delete_student(request, id):
    student.objects.get(id=id).delete()
    return redirect('view_records')