from django.shortcuts import render

from django.http import HttpResponse

def index(request):

    number={
        "num1":-1
        }
    return render(request,'index.html',number)


def about(request):
    return render(request,'about.html')
