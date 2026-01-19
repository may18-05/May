from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    IS_LEARNER = 'learner'
    IS_EXPERT = 'expert'
    ROLE_CHOICES = [('learner', 'Learner'), ('expert', 'Expert/Instructor')]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='learner')
    bio = models.TextField(blank=True)
    skills = models.CharField(max_length=255, help_text="Interests or Expertise")

class MentorshipSession(models.Model):
    mentor = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='mentor_sessions')
    learner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='mentee_sessions')
    session_date = models.DateTimeField()
    topic = models.CharField(max_length=255)
    notes = models.TextField(blank=True)