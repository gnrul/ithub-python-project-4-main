from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView
from django.shortcuts import redirect
from django.contrib import messages
from .models import Course, Topic
from assignments.models import Assignment, Submission

class CourseListView(LoginRequiredMixin, ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'

    def get_queryset(self):
        student = self.request.user.student
        return Course.objects.filter(group=student.group).select_related('discipline', 'group')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        student = self.request.user.student
        for course in context['courses']:
            topics = Topic.objects.filter(discipline=course.discipline)
            assignments = Assignment.objects.filter(topic__in=topics)
            total_max = sum(a.weight for a in assignments)
            submissions = Submission.objects.filter(student=student, assignment__in=assignments)
            total_score = sum(s.score or 0 for s in submissions)
            course.total_score = total_score
            course.total_max = total_max
            if total_max:
                percent = total_score / total_max * 100
                if percent >= 85:
                    course.grade = 5
                elif percent >= 70:
                    course.grade = 4
                elif percent >= 55:
                    course.grade = 3
                else:
                    course.grade = 2
            else:
                course.grade = '-'
        return context

class CourseDetailView(LoginRequiredMixin, DetailView):
    model = Course
    template_name = 'courses/course_detail.html'
    context_object_name = 'course'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        course = self.get_object()
        topics = Topic.objects.filter(discipline=course.discipline).order_by('ordering_number')
        student = self.request.user.student
        topics_data = []
        for topic in topics:
            assignment = Assignment.objects.filter(topic=topic).first()
            submission = None
            if assignment:
                submission = Submission.objects.filter(student=student, assignment=assignment).first()
            topics_data.append({
                'topic': topic,
                'assignment': assignment,
                'submission': submission,
            })
        context['topics_data'] = topics_data
        context['total_hours'] = sum(t.duration for t in topics)
        assignments = Assignment.objects.filter(topic__in=topics)
        context['total_max'] = sum(a.weight for a in assignments)
        submissions = Submission.objects.filter(student=student, assignment__in=assignments)
        context['total_score'] = sum(s.score or 0 for s in submissions)
        return context

class TopicDetailView(LoginRequiredMixin, DetailView):
    model = Topic
    template_name = 'courses/topic_detail.html'
    context_object_name = 'topic'
    pk_url_kwarg = 'topic_id'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        topic = self.get_object()
        assignment = Assignment.objects.filter(topic=topic).first()
        student = self.request.user.student
        submission = None
        if assignment:
            submission = Submission.objects.filter(student=student, assignment=assignment).first()
        context['assignment'] = assignment
        context['submission'] = submission
        return context

    def post(self, request, *args, **kwargs):
        topic = self.get_object()
        assignment = Assignment.objects.filter(topic=topic).first()
        if not assignment:
            messages.error(request, "К этой теме не привязана контрольная точка")
            return redirect('topic_detail', topic_id=topic.pk)
        student = request.user.student
        answer = request.POST.get('answer')
        if not answer:
            messages.error(request, "Поле ответа обязательно")
            return redirect('topic_detail', topic_id=topic.pk)
        Submission.objects.create(
            student=student,
            assignment=assignment,
            answer=answer,
            score=None
        )
        messages.success(request, "Ответ успешно отправлен на проверку")
        return redirect('topic_detail', topic_id=topic.pk)