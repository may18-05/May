from django.db import models
from django.conf import settings 

class Course(models.Model):
    title = models.CharField(max_length=200)
    instructor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='courses_taught')
    description = models.TextField(blank=True)
    difficulty = models.CharField(
        max_length=20, 
        choices=[('basic', 'Basic'), ('intermediate', 'Intermediate'), ('advanced', 'Advanced')],
        default='basic'
    )
    students = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name='enrolled_courses', blank=True)

    def __str__(self):
        return self.title

class Webinar(models.Model):
    title = models.CharField(max_length=200)
    host = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='hosted_webinars')
    scheduled_at = models.DateTimeField()
    link = models.URLField(blank=True)

    def __str__(self):
        return self.title

class Project(models.Model):
    """Created by Experts as assignments for a course"""
    title = models.CharField(max_length=200)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='projects')
    description = models.TextField(blank=True)
    due_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.title

class ProjectSubmission(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='submissions')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='my_submissions')
    
    # We add null=True and blank=True so existing rows don't crash the migration
    submission_url = models.URLField(
        max_length=500, 
        null=True, 
        blank=True, 
        help_text="Link to your project (GitHub, etc.)"
    )
    
    comment = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    is_graded = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.student.username} - {self.project.title}"