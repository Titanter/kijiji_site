from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout

from .forms import RegisterForm
# Create your views here.
def loginPage(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            
            
        else:
            messages.info(request, 'Username or password is incorrect')
            
    else:
        return render(request,'login.html')
        
    context={}
    return render(request,'login.html',context)
    
def registerPage(request):
    form = RegisterForm()
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if(form.is_valid()):
            form.save()
    
    context={'form':form}
    return render(request,'register.html',context)
    
# def logoutUser(request):
    # logout(request)
    # return redirect('')