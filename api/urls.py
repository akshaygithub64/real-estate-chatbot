from django.urls import path
from . import views
urlpatterns = [
    path('process-query/', views.process_query, name='process_query'),
    path('upload/', views.upload_file, name='upload_file'),
]
     