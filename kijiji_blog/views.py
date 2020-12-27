from django.shortcuts import render
from django.http import HttpResponse
from kijiji_dataModel.models import Item, Comment
# Create your views here.
def index(request):
    return render(request, 'index.html')

def myItems(request):
    items = Item.objects.filter(owner = request.user.username)
    return render(request, 'myItems.html', {'items':items})

def allItems(request):
    items = Item.objects.all()
    return render(request, 'allItems.html', {'items':items})

def toBuyItems(request):
    items = Item.objects.filter(bought = True)
    return render(request, 'toBuyItems.html', {'items':items})

def singleItem(request, id):
    item = Item.objects.get(id = id)
    
    if item is not None:
        
        title = item.title
        owner = item.owner
        price = item.price
        description = item.description
        liked = item.liked
        bought = item.bought
        
        return render(request, 'singleItem.html', {'item': item, 'title': title, 'owner': owner, 'price': price, 'description': description, 'liked': liked, 'bought': bought})
    
    else:
        return (request, 'singleItem.html', {'item':item})

def chatRoom(request, owner):
    return render(request, 'chatRoom.html', owner)