from django.urls import path
from .views import upload_word

urlpatterns = [
    path('', upload_word, name='upload_word'),
]