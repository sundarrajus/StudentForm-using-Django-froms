from django.shortcuts import render
from app.forms import *
from django.http import HttpResponse

def student(request):
    ESFO=studentform()
    d={'ESFO':ESFO}
    if request.method=='POST':
        SFDO=studentform(request.POST)
        if SFDO.is_valid():
            return HttpResponse(str(SFDO.cleaned_data))
        else:
            return HttpResponse('Invalid data')

    return render(request,'student.html',d)