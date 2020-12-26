from django.shortcuts import render
from kijiji_dataModel.models import Profile
from  .models import PMMessage,PMChatRoom, PMChatUsers
from django.contrib.auth.models import User
from .forms import PMMessageForm
from django import http
# Create your views here.
#returns lobby of the chat
def index(request):
    #returns list of users to chat with
    users = User.objects.all().exclude(id = request.user.id);
    return render(request, 'lobby.html', {'users':users})

#createNewRoom with new users
def createNewRoom(request, username):
    #creates PrivateMessageChatroom
    chatroom = PMChatRoom()
    chatroom.save()
    #retrieves sender and receiver
    sender = Profile.objects.get(user=request.user)
    receiver = User.objects.get(username=username)
    #creates table to look for users of a chatroom
    chatUsers = PMChatUsers(room_id = chatroom.room_id, sen = sender.user, rec = receiver)
    chatUsers.save()
    #returns room_id once created
    return chatroom.room_id
    
#returns chatRoom to communicate with another user
def chatRoom(request, username):
    #checks is user entered own user
    if username == str(request.user):
        return http.HttpResponseRedirect('/chat/')
    
    #checks if users exist within the db
    try:
        sender = Profile.objects.get(user=request.user)
        otherUser = User.objects.get(username=username)
    except Profile.DoesNotExist:
        return http.HttpResponseRedirect('/chat/')
    except User.DoesNotExist:
        return http.HttpResponseRedirect('/chat/')
        
    #attempts to find the room by checking for empty queries
    #assigns room_id by filtering objects.
    #retrieves existing messages within the db
    try:
        chatUser = PMChatUsers.objects.get(sen_id = otherUser.id, rec_id=sender.user_id)
        room_id = chatUser.room_id
    except PMChatUsers.DoesNotExist:
        try:
            chatUser = PMChatUsers.objects.get(sen_id = sender.user_id, rec_id=otherUser.id)
            room_id = chatUser.room_id
        except PMChatUsers.DoesNotExist:
            #if no room exists a new one is created
            room_id=createNewRoom(request, username)
            
    chatroom = PMChatRoom.objects.get(room_id = room_id)
    #orders messages by the time they were sent
    messages = PMMessage.objects.filter(room = chatroom).order_by('sent');
    messages = messages.values();
    
    #checks if message form is ready to be sent
    if request.method == 'POST':
        form = PMMessageForm(request.POST)
        
        if form.is_valid():
            #creates message and stores in into db
            message = form.cleaned_data['message']
            e = PMMessage(content = message, room = chatroom, user = sender.user, name=str(sender.user))
            e.save()
            #refreshes thhe page and db once message is sent
            return http.HttpResponseRedirect('/chat/'+username)
    else:
        form = PMMessageForm()
    #renders the form with new messages
    return render(request, 'chatRoom.html', {'form': form,'messages':messages, 'title':username, 'sender':str(request.user)})
    