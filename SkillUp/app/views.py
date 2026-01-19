from django.shortcuts import render
from accounts.models import CustomUser, MentorshipSession
from learning.models import Course, Webinar, Project # This is the correct source

def home(request):
    context = {'title': "SkillUp"}
    
    if request.user.is_authenticated:
        user = request.user
        context['webinars'] = Webinar.objects.all().order_by('scheduled_at')[:3]
        
        if getattr(user, 'role', None) == 'expert':
            context['title'] = "Expert Workspace"
            context['courses'] = Course.objects.filter(instructor=user)
            context['sessions'] = MentorshipSession.objects.filter(mentor=user)
        else:
            context['title'] = "Learner Path"
            context['courses'] = Course.objects.all()
            context['projects'] = Project.objects.all()
            context['sessions'] = MentorshipSession.objects.filter(learner=user)
            
    return render(request, 'app/home.html', context)