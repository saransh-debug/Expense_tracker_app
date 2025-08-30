from django.urls import path ,include
from . import views
urlpatterns = [
    path('' , views.home ,name='home'),
    path('delete_task/<uuid>' , views.delete_task , name='delete_task')
]