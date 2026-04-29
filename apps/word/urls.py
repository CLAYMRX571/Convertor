from django.urls import path
from .views import upload_docx

urlpatterns = [
    path('', upload_docx, name='upload'),
]