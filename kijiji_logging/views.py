from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from .forms import RegisterForm, UpdateForm
from kijiji_dataModel.models import Profile
from django.contrib.auth.models import User
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.forms import PasswordChangeForm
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

def resetPassword(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Important!
            messages.success(request, 'Your password was successfully updated!')
            return redirect('change_password')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'change_password.html', {
        'form': form
    })


def EditView(request):
  
    instance = Profile.objects.get(user=request.user)
    user_instance = User.objects.get(id=request.user.id)
    
    if request.method == 'POST':
        form = UpdateForm(request.POST,request.FILES,instance=instance)
        if form.is_valid():
            form.save()
            return redirect('../profilePage')
    else:
        passform=PasswordChangeForm(request.user)
        form = UpdateForm()
    return render(request, 'profile.html',{'form':form, 'imgsrc':instance.profile_image, 'profile':user_instance})
    