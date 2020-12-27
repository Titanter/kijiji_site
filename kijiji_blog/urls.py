from django.urls import path
from . import views
urlpatterns = [
    path('', views.index, name='index'), #sets the path for the view
    path('blog/myItems/',views.myItems, name='myItems'),
    path('blog/allItems/',views.allItems, name='allItems'),
    path('blog/toBuyItems/',views.toBuyItems, name='toBuyItems'),
    path('blog/<int:id>/',views.singleItem, name='singleItem'),
    path('chat/<str:owner>/',views.chatRoom, name='chatRoom'),
    ]