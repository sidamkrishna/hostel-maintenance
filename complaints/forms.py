from django import forms
from complaints.models import Complaint 

class ComplaintForm(forms.ModelForm):
    class Meta:
        model = Complaint
        fields = ['student_name', 'room_number', 'issue_type', 'description', 'photo', 'priority']

        widgets = {
            'student_name': forms.TextInput(attrs={'placeholder': 'Your full name', 'class': 'form-control'}),
            'room_number': forms.TextInput(attrs={'placeholder': 'Your room number', 'class': 'form-control'}),
            'issue_type': forms.Select(attrs={'class': 'form-select'}),
            'description': forms.Textarea(attrs={'placeholder': 'Describe the issue...', 'class': 'form-control', 'rows': 4}),
            'photo': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'priority': forms.Select(attrs={'class': 'form-select'})
        }
  