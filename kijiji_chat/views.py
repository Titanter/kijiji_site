from django.shortcuts import render
from kijiji_dataModel.models import kijiji_user
from  .models import PMMessage,PMChatRoom, PMChatUsers
from .forms import PMMessageForm
from django import http
# Create your views here.
# chatroom = PMChatRoom(users = )
def createNewRoom():
    chatroom = PMChatRoom()
    chatroom.save()
    
    sender = User.objects.get(username='test_user')
    receiver = User.objects.get(username='test_user2')
    
    chatUsers = PMChatUsers(room_id = chatroom, users = sender)
    chatUsers.save()
    
    chatUsers = PMChatUsers(room_id = chatroom, users = receiver)
    chatUsers.save()
    

def chatRoom(request):
    
    createNewRoom()
    
    sender = kijiji_user.objects.get(username='test_user')
    
    chatUser = PMChatUsers.objects.get(users = sender)
    
    chatroom = PMChatRoom.objects.get(room_id= chatUser.room_id)
    
    messages = PMMessage.objects.filter(room = chatroom).order_by('sent');
    messages = messages.values();
    # print(messages)
    
    
    if request.method == 'POST':
        form = PMMessageForm(request.POST)
        if form.is_valid():
            message = form.cleaned_data['message']
            e = PMMessage(content = message, room = chatroom, user = sender )
            e.save()
            print(message) # does nothing, just trigger the validation
            return http.HttpResponseRedirect('/chat/')
    else:
        form = PMMessageForm()
    
    return render(request, 'chatRoom.html', {'form': form,'messages':messages})