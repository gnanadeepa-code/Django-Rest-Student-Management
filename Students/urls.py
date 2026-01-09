from django.urls import path
from .views import StudentAPI

urlpatterns = [
    path('studentapi/', StudentAPI.as_view(), name='student-api'),
    path('studentapi/<int:student_id>/', StudentAPI.as_view(), name='student-api'),
]
