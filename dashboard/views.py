from django.shortcuts import render,redirect
from .forms import UserForm
from django.contrib.auth import authenticate,login,logout
from .models import Product


# Create your views here.

def home(request):
    total=Product.objects.all()
    return render (request, 'home.html' , { 'products':total })

def signin(request):
    if request.method == 'POST' :
        username=request.GET.get('email')
        password=request.GET.get('password2')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(user)
            return redirect('home')
    
    return render(request,'login.html')
    
def signout(request):
    logout(request)
    return redirect('home')

def signup(request):
    form=UserForm()
    if request.method == 'POST' :
        form=UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect( 'login')
    return render(request,'register.html',{'form':form})
    
    

