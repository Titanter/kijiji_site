from django import forms
from django.contrib.auth.forms import UserCreationForm, ModelForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username','email','password1','password2']
        
class ProfileUpdateForm(ModelForm):
    class Meta:
        model = User
        fields ['username','password','']