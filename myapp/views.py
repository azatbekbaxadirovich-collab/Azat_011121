from django.shortcuts import render
from  .models import Students,Phones

# Create your views here.

def uy(request):
    return render(request,'home.html')


def homepage(request):
    studentler=Students.objects.all()
    points = [4, 5, 7]
    phones=Phones.objects.all()


    context = {
        'oqishlar': studentler,
        'ball': points,
        'telefonlar':phones}

    return render(request, 'home.html', context=context)



def about(request):
    return render(request,'about.html')