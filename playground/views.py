from django.shortcuts import render
from django.http import HttpResponse


def say_hello(req):
    return render(req, "hello.html", {"name": "Amr Chem"})
