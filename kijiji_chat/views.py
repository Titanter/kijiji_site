from django.shortcuts import render
from  .models import PMMessage,PMChatRoom
from .forms import PMMessageForm
from django import http
# Create your views here.
#chatroom = PMChatRoom(users = )
messages = PMMessage.objects;

def chatRoom(request):
    if request.method == 'POST':
        form = PMMessageForm(request.POST)
        if form.is_valid():
            message = form.cleaned_data['message']
            e = PMMessage(content = message)
            e.save()
            print(message) # does nothing, just trigger the validation
            return http.HttpResponseRedirect('/chat/')
    else:
        form = PMMessageForm()
    return render(request, 'chatRoom.html', {'form': form,'messages':messages})