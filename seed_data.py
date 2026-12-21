"""Idempotent seed data for the deployed Online Course app."""
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
import django
django.setup()
from django.contrib.auth.models import User
from django.utils import timezone
from onlinecourse.models import (Choice, Course, Enrollment, Instructor,
                                 Learner, Lesson, Question, Submission)

admin, _ = User.objects.get_or_create(username='admin', defaults={'email': 'hkft7000@gmail.com'})
admin.set_password('Admin@12345'); admin.is_staff = True; admin.is_superuser = True; admin.save()
learner_user, _ = User.objects.get_or_create(username='hafiz', defaults={'email': 'hkft7000@gmail.com'})
learner_user.set_password('Hafiz@12345'); learner_user.save()
inst, _ = Instructor.objects.get_or_create(user=admin, defaults={'full_time': True, 'total_learners': 120})
Learner.objects.get_or_create(user=learner_user, defaults={'occupation': 'developer', 'social_link': 'https://github.com/HxSageterrius'})
c1, _ = Course.objects.get_or_create(name='Python Programming Basics', defaults={'description': 'Learn Python from scratch: variables, loops, functions and data structures with hands-on exercises.', 'pub_date': timezone.now().date(), 'image': 'course_images/python.png', 'total_enrollment': 1})
c1.instructors.add(inst)
c2, _ = Course.objects.get_or_create(name='Django Web Development', defaults={'description': 'Build full-stack web applications with Django, templates, forms and databases.', 'pub_date': timezone.now().date(), 'image': 'course_images/django.png', 'total_enrollment': 1})
c2.instructors.add(inst)
Lesson.objects.get_or_create(course=c1, title='Introduction to Python', defaults={'order': 1, 'content': 'Python is a high-level, interpreted programming language known for its readability.'})
Lesson.objects.get_or_create(course=c1, title='Variables and Data Types', defaults={'order': 2, 'content': 'Variables store data values. Python supports int, float, str, bool, list, tuple and dict.'})
Lesson.objects.get_or_create(course=c2, title='Django Overview', defaults={'order': 1, 'content': 'Django is a high-level Python web framework that encourages rapid development.'})
qs = [('Which keyword is used to define a function in Python?', [('def', True), ('function', False), ('func', False), ('define', False)]),
      ('Which of the following is a mutable data type in Python?', [('list', True), ('tuple', False), ('str', False), ('int', False)]),
      ('What does the len() function return?', [('The number of items in an object', True), ('The memory address', False), ('The data type', False), ('The first element', False)])]
for qt, choices in qs:
    q, _ = Question.objects.get_or_create(course=c1, question_text=qt)
    for t, ok in choices:
        Choice.objects.get_or_create(question=q, choice_text=t, defaults={'is_correct': ok})
enr, _ = Enrollment.objects.get_or_create(user=learner_user, course=c1, defaults={'mode': 'honor', 'rating': 5.0})
sub, _ = Submission.objects.get_or_create(enrollment=enr)
sub.choices.set(Choice.objects.filter(question__course=c1, is_correct=True))
print('seeded:', Course.objects.count(), 'courses,', Question.objects.count(), 'questions')
