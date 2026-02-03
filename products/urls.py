from django.urls import path
from . import views,new
urlpatterns = [
    path('', views.index, name='index'),
    path('new', views.new, name='new'),
]