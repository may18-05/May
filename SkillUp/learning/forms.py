from django import forms
from .models import Course, Webinar

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['title', 'description', 'difficulty']
        # We exclude 'instructor' because we'll set it automatically

class WebinarForm(forms.ModelForm):
    class Meta:
        model = Webinar
        fields = ['title', 'scheduled_at', 'link']
        widgets = {
            # This turns the input into a native browser date/time picker
            'scheduled_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }