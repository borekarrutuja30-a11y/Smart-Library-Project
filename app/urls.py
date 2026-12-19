from django.urls import path
from .import views
urlpatterns = [
    path("", views.dashboard,name="dashboard"),
    path("records/",views.view_records,name="view_records"),
    path("add-Book/",views.add_Book,name="add_Book"),
    path('add-student/',views.add_student,name="add_student"),
    path('delete-book/<int:id>/', views.delete_book, name='delete_book'),
path('delete-student/<int:id>/', views.delete_student, name='delete_student'),
]
