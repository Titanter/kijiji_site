from django.urls import path
from . import views
urlpatterns = [
    path('registerPage/',views.registerPage, name='registerPage'),
    path('loginPage/', views.loginPage, name='loginPage'), #sets the path for the loginPage
    ]