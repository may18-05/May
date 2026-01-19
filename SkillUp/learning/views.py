from django.shortcuts import get_object_or_404
from django.views.generic import CreateView, ListView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .models import Course, Webinar, Project, ProjectSubmission
from .forms import CourseForm, WebinarForm

# --- COURSE VIEWS ---

class CourseCreateView(LoginRequiredMixin, CreateView):
    model = Course
    form_class = CourseForm
    template_name = 'learning/course_form.html'
    success_url = reverse_lazy('learning:course_list')

    def form_valid(self, form):
        form.instance.instructor = self.request.user
        return super().form_valid(form)

class CourseListView(ListView):
    model = Course
    template_name = 'learning/course_list.html'
    context_object_name = 'courses'

class CourseUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Course
    form_class = CourseForm
    template_name = 'learning/course_form.html'
    success_url = reverse_lazy('learning:course_list')

    def test_func(self):
        return self.request.user == self.get_object().instructor

class CourseDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Course
    template_name = 'learning/course_confirm_delete.html'
    success_url = reverse_lazy('learning:course_list')

    def test_func(self):
        return self.request.user == self.get_object().instructor


# --- WEBINAR VIEWS ---

class WebinarListView(ListView):
    model = Webinar
    template_name = 'learning/webinar_list.html'
    context_object_name = 'webinars'
    ordering = ['scheduled_at']

class WebinarCreateView(LoginRequiredMixin, CreateView):
    model = Webinar
    form_class = WebinarForm
    template_name = 'learning/webinar_form.html'
    success_url = reverse_lazy('learning:webinar_list')

    def form_valid(self, form):
        form.instance.host = self.request.user
        return super().form_valid(form)


# --- DASHBOARD VIEW ---

class DashboardView(LoginRequiredMixin, ListView):
    model = Course
    template_name = 'learning/dashboard.html'
    context_object_name = 'enrolled_courses'

    def get_queryset(self):
        # Courses the user is LEARNING
        return self.request.user.enrolled_courses.all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        
        # 1. Pull ALL upcoming Webinars for the sidebar/section
        # We order by date so the soonest appears first
        context['upcoming_webinars'] = Webinar.objects.all().order_by('scheduled_at')

        # 2. Check for Expert role (using .lower() for safety)
        if hasattr(user, 'role') and str(user.role).lower() == 'expert':
            # Courses this user teaches
            context['teaching_courses'] = user.courses_taught.all()
            
            # Recent submissions from students across all their courses
            context['recent_submissions'] = ProjectSubmission.objects.filter(
                project__course__instructor=user
            ).order_by('-submitted_at')[:5]

        # 3. For Learners: Get available projects for their enrolled courses
        else:
            context['available_projects'] = Project.objects.filter(
                course__in=context['enrolled_courses']
            ).order_by('due_date')

        return context


# --- PROJECT & SUBMISSION VIEWS ---

class ProjectCreateView(LoginRequiredMixin, UserPassesTestMixin, CreateView):
    model = Project
    fields = ['title', 'course', 'description', 'due_date']
    template_name = 'learning/project_form.html'
    success_url = reverse_lazy('learning:dashboard')

    def test_func(self):
        return self.request.user.role == 'expert'

    def form_valid(self, form):
        # Additional check to ensure expert owns the course they are adding a project to
        if form.instance.course.instructor != self.request.user:
            form.add_error('course', "You can only create projects for your own courses.")
            return self.form_invalid(form)
        return super().form_valid(form)

class SubmissionCreateView(LoginRequiredMixin, CreateView):
    model = ProjectSubmission
    fields = ['submission_url', 'comment']
    template_name = 'learning/submission_form.html'
    success_url = reverse_lazy('learning:dashboard')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetch the project object so we can show its title in the submission form
        context['project'] = get_object_or_404(Project, pk=self.kwargs['project_id'])
        return context

    def form_valid(self, form):
        form.instance.student = self.request.user
        form.instance.project = get_object_or_404(Project, pk=self.kwargs['project_id'])
        return super().form_valid(form)
    
class SubmissionListView(LoginRequiredMixin, UserPassesTestMixin, ListView):
    model = ProjectSubmission
    template_name = 'learning/submission_list.html'
    context_object_name = 'submissions'

    def test_func(self):
        return self.request.user.role == 'expert'

    def get_queryset(self):
        # Only show submissions for projects that belong to this Expert's courses
        return ProjectSubmission.objects.filter(project__course__instructor=self.request.user).order_by('-submitted_at')