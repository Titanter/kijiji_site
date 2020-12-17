from django.shortcuts import render
from  .models import PMMessage,PMChatRoom
from .forms import PMMessageForm
from django import http
# Create your views here.
# chatroom = PMChatRoom(users = )


def chatRoom(request):
    #chatroom = PMChatRoom.objects.filter( )
    chatroom = PMChatRoom.objects.get(pk=2)
    
    if(chatroom is None):
        chatroom = PMChatRoom()
        chatroom.save()
    
    messages = PMMessage.objects.filter(room = chatroom).order_by('sent');
    
    if request.method == 'POST':
        form = PMMessageForm(request.POST)
        if form.is_valid():
            message = form.cleaned_data['message']
            e = PMMessage(content = message, room = chatroom)
            e.save()
            print(message) # does nothing, just trigger the validation
            return http.HttpResponseRedirect('/chat/')
    
    else:
        form = PMMessageForm()
    
    return render(request, 'chatRoom.html', {'form': form,'messages':messages})