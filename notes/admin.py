from django.contrib import admin
from .models import Subject, Note

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)

@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ('title', 'subject', 'uploaded_at')
    list_filter = ('subject', 'uploaded_at')
    search_fields = ('title', 'subject__name')
