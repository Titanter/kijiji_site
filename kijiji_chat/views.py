from django.shortcuts import render
from kijiji_dataModel.models import Profile
from  .models import PMMessage,PMChatRoom, PMChatUsers
from django.contrib.auth.models import User
from .forms import PMMessageForm
from django import http
# Create your views here.
#returns lobby of the chat
def index(request):
    users = User.objects.all().exclude(id = request.user.id);
    return render(request, 'lobby.html', {'users':users})

#createNewRoom with new user
def createNewRoom(request, username):

    chatroom = PMChatRoom()
    chatroom.save()
    
    sender = Profile.objects.get(user=request.user)

    receiver = User.objects.get(username=username)

    chatUsers = PMChatUsers(room_id = chatroom.room_id, sen = sender.user, rec = receiver)
    chatUsers.save()
    
    return chatroom.room_id
    
#returns chatRoom to communicate with another user
def chatRoom(request, username):
    if username == str(request.user):
        return http.HttpResponseRedirect('/chat/')
    
    print(request.user)
    sender = Profile.objects.get(user=request.user)
    otherUser = User.objects.get(username=username)
    
    #attempts to find the room by checking for empty queries
    #assigns room_id by filtering objects.
    try:
        chatUser = PMChatUsers.objects.get(sen_id = otherUser.id, rec_id=sender.user_id)
        room_id = chatUser.room_id
    except PMChatUsers.DoesNotExist:
        try:
            chatUser = PMChatUsers.objects.get(sen_id = sender.user_id, rec_id=otherUser.id)
            room_id = chatUser.room_id
        except PMChatUsers.DoesNotExist:
            room_id=createNewRoom(request, username)
        
    chatroom = PMChatRoom.objects.get(room_id = room_id)
    #orders messages by the time they were sent
    messages = PMMessage.objects.filter(room = chatroom).order_by('sent');
    messages = messages.values();
    
    #checks if message is to be sent
    if request.method == 'POST':
    
        form = PMMessageForm(request.POST)
        
        if form.is_valid():
            #creates message and stores in into db
            message = form.cleaned_data['message']
            e = PMMessage(content = message, room = chatroom, user = sender.user, name=str(sender.user))
            e.save()
            
            return http.HttpResponseRedirect('/chat/'+username)
    else:
        form = PMMessageForm()
        
    return render(request, 'chatRoom.html', {'form': form,'messages':messages, 'title':username, 'sender':str(request.user)})
    
    