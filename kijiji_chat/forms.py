from django import forms

class PMMessageForm(forms.Form):
    message = forms.CharField(widget=forms.Textarea)