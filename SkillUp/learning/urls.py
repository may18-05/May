from django.urls import path
from . import views

app_name = 'learning'

urlpatterns = [
    path('courses/', views.CourseListView.as_view(), name='course_list'),
    path('courses/create/', views.CourseCreateView.as_view(), name='course_create'),
    # New paths below
    path('courses/<int:pk>/edit/', views.CourseUpdateView.as_view(), name='course_update'),
    path('courses/<int:pk>/delete/', views.CourseDeleteView.as_view(), name='course_delete'),
    path('webinars/', views.WebinarListView.as_view(), name='webinar_list'),
    path('webinars/create/', views.WebinarCreateView.as_view(), name='webinar_create'),
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),
    path('project/<int:project_id>/submit/', views.SubmissionCreateView.as_view(), name='project_submit'),
    path('project/create/', views.ProjectCreateView.as_view(), name='project_create'),
    path('submissions/', views.SubmissionListView.as_view(), name='submission_list'), # Ensure this line exists!

]
