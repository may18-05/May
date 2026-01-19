from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')), # Points to the app folder
    path('accounts/', include('accounts.urls')), # For login/logout
    path('learning/', include('learning.urls')),
]