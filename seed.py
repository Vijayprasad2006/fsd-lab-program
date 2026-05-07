import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fsd_lab_project.settings')
django.setup()

from reg_page.models import student, course

# Add some courses
c1 = course.objects.create(coursecode='CS101', coursename='Introduction to Computer Science', credits=4)
c2 = course.objects.create(coursecode='CS102', coursename='Data Structures', credits=4)

# Add some students
s1 = student.objects.create(usn='1RV21CS001', name='Alice', sem=3)
s2 = student.objects.create(usn='1RV21CS002', name='Bob', sem=3)

# Enroll
s1.enrollment.add(c1)
s2.enrollment.add(c2)
s1.enrollment.add(c2)

print("Database seeded!")
