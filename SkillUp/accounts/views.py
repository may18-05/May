from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.forms import UserCreationForm
from django import forms
from .models import CustomUser

# --- THE FORMS (Validation Logic) ---

class CustomUserCreationForm(UserCreationForm):
    """Used for the 'Create' part of User CRUD (Registration)"""
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        # Adding your custom fields to the signup form
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email', 'role', 'skills',)

class CustomUserChangeForm(forms.ModelForm):
    """Used for the 'Update' part of User CRUD (Profile Edit)"""
    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'bio', 'skills', 'role']


# --- THE VIEWS (CRUD Logic) ---

class SignUpView(CreateView):
    """CRUD: Create - Allows new users to join the platform"""
    form_class = CustomUserCreationForm
    template_name = 'registration/signup.html'
    success_url = reverse_lazy('accounts:login')

class ProfileUpdateView(LoginRequiredMixin, UpdateView):
    """CRUD: Update - Allows users to maintain their digital identity"""
    model = CustomUser
    form_class = CustomUserChangeForm # Using the form for better validation
    template_name = 'registration/profile_edit.html'
    success_url = reverse_lazy('app:home')

    def get_object(self):
        return self.request.user

class ProfileDeleteView(LoginRequiredMixin, DeleteView):
    """CRUD: Delete - Allows users to remove their data"""
    model = CustomUser
    template_name = 'registration/profile_confirm_delete.html'
    success_url = reverse_lazy('app:home')

    def get_object(self):
        return self.request.user