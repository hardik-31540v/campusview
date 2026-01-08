from django import forms
from .models import Issue

class IssueForm(forms.ModelForm):
    class Meta:
        model = Issue
        fields = [
            'title',
            'description',
            'category',
            'building',
            'room_details',
            'image',
            'latitude',
            'longitude',
        ]
