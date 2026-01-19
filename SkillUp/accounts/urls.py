from django.urls import path
from django.contrib.auth import views as auth_views
from .views import SignUpView, ProfileUpdateView, ProfileDeleteView

app_name = 'accounts'

urlpatterns = [
    # Built-in Django Login
    path('login/', auth_views.LoginView.as_view(), name='login'),    
    # Built-in Django Logout
    path('logout/', auth_views.LogoutView.as_view(next_page='app:home'), name='logout'),
    
    # Your Custom Views
    path('signup/', SignUpView.as_view(), name='signup'),
    path('profile/edit/', ProfileUpdateView.as_view(), name='profile_edit'),
    path('profile/delete/', ProfileDeleteView.as_view(), name='profile_delete'),
]