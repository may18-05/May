from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser  # Changed from User

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = CustomUser  # Changed from User
        fields = ['first_name', 'last_name', 'bio', 'skills']
        
class CustomUserChangeForm(forms.ModelForm):
    class Meta:
        model = CustomUser  # Changed from User
        fields = ['first_name', 'last_name', 'email', 'bio', 'skills', 'role']
        widgets = {
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'skills': forms.TextInput(attrs={'class': 'form-control'}),
            'role': forms.Select(attrs={'class': 'form-select'}),
        }

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email', 'role', 'skills',)