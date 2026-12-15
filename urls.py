from django.urls import path
from .views import (
    StudentListCreateView,
    StudentDetailView,
    RegisterView,
    LoginView
)

urlpatterns = [

    path('register/', RegisterView.as_view()),

    path('login/', LoginView.as_view()),

    path('students/', StudentListCreateView.as_view()),

    path('students/<int:pk>/', StudentDetailView.as_view()),

]