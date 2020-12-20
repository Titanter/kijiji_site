from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout


from .forms import RegisterForm
# Create your views here.
def loginPage(request):
    #checks if the page was submitted
    if request.method == 'POST':
        #retreives user and pass
        username = request.POST.get('username')
        password = request.POST.get('password')
        #authenticates the user
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
        #logins user and sends it back to home page
            login(request, user)
            return redirect('../../')
        else:
            #else throws message error
            messages.error(request, 'Username or password is incorrect')
            
    #returns login html
    return render(request,'login.html')
#Registers the user
def registerPage(request):
    #creates new register form
    form = RegisterForm()
    #checks if form is submitted
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if(form.is_valid()):
            #registers user and returns to loginpage
            form.save()
            return redirect('../loginPage')
            
    context={'form':form}
    #renders register form with form
    return render(request,'register.html',context)
    
#Logs out the current user
def logoutView(request):
    logout(request)
    return redirect('../../')