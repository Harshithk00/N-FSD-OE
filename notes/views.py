from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Subject, Note
from .forms import NoteUploadForm

def home(request):
    subjects = Subject.objects.all()
    recent_notes = Note.objects.order_by('-uploaded_at')[:5]
    return render(request, 'notes/home.html', {
        'subjects': subjects,
        'recent_notes': recent_notes
    })

def subject_detail(request, subject_id):
    subject = get_object_or_404(Subject, pk=subject_id)
    notes = subject.notes.all().order_by('-uploaded_at')
    return render(request, 'notes/subject_detail.html', {
        'subject': subject,
        'notes': notes
    })

def upload_note(request):
    if request.method == 'POST':
        form = NoteUploadForm(request.POST, request.FILES)
        if form.is_valid():
            note = form.save()
            messages.success(request, f'Successfully uploaded "{note.title}"!')
            return redirect('subject_detail', subject_id=note.subject.id)
    else:
        form = NoteUploadForm()
    
    return render(request, 'notes/upload_note.html', {'form': form})
