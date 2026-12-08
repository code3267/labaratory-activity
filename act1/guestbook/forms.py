from django import forms
from .models import Entry


class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['visitor_name', 'note']
        widgets = {
            'visitor_name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'note': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Write your message...'}),
        }