from django.urls import path
from . import views

# URLsConf
urlpatterns = [
    path("hello/", views.say_hello),
]
