from django import forms
from .models import Note, Subject

class NoteUploadForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'subject', 'file', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'file': forms.FileInput(attrs={'class': 'form-control', 'accept': '.pdf'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }
