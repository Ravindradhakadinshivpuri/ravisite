from django.shortcuts import render, redirect
from .models import save
from .models import Info


def home(request):
    return render(request, 'index.html')



def login(request):


    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        mobile = request.POST['mobile']
        message = request.POST['message']
        a=save(name=name,email=email,mobile=mobile,message=message )
        a.save()
        return redirect("/company/")
        
    return render(request, 'login.html')


def company(request):
    return render(request, 'company.html')

def team(request):
    return render(request, 'team.html')
def about(request):
    return render(request, 'about.html')

def info(request):


    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        mobile = request.POST['mobile']
        desc = request.POST['desc']
        b=Info(name=name,email=email,mobile=mobile,desc=desc)
        b.save()
        return redirect("/co/")
        
    return render(request, 'info.html')




def python(request):
    return render(request, 'python.html')


def java(request):
    return render(request, 'java.html')

def html(request):
    return render(request, 'html.html')

def css(request):
    return render(request, 'css.html')


def learn(request):
    return render(request, 'learn.html')

def co(request):
    return render(request, 'co.html')