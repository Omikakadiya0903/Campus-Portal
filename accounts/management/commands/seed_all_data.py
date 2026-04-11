from django.core.management.base import BaseCommand
from django.utils import timezone
import datetime
import random

# Import models
from accounts.models import CustomUser
from wellness.models import WellnessQuery, CounsellingSession
from buggy.models import TimetableEntry
from helpgroup.models import DiscussionPost, Reply
from canteen.models import Canteen, Feedback
from chatbot.models import FAQEntry
from guestroom.models import GuestRoom, Booking
from attendance.models import AttendanceRecord, CourseCriteria
from partnerfi.models import ProjectInterest
from projectext.models import Project

class Command(BaseCommand):
    help = 'Seeds the database with hardcoded mock data for all features so you can test them easily.'

    def handle(self, *args, **kwargs):
        self.stdout.write("Seeding database with general mock data...")

        # 1. ACCOUNTS (Users)
        admin1, _ = CustomUser.objects.get_or_create(username='admin1', defaults={'role': 'admin', 'email': 'admin1@campus.edu', 'first_name': 'Admin', 'last_name': 'User'})
        admin1.set_password('testpass123')
        admin1.save()

        teacher1, _ = CustomUser.objects.get_or_create(username='teacher1', defaults={'role': 'teacher', 'email': 'teacher1@campus.edu', 'first_name': 'Test', 'last_name': 'Teacher'})
        teacher1.set_password('testpass123')
        teacher1.save()

        student1, _ = CustomUser.objects.get_or_create(username='student1', defaults={'role': 'student', 'student_id': 'ID1', 'email': 'student1@campus.edu', 'first_name': 'Alice', 'last_name': 'Smith'})
        student1.set_password('testpass123')
        student1.save()

        student2, _ = CustomUser.objects.get_or_create(username='student2', defaults={'role': 'student', 'student_id': 'ID2', 'email': 'student2@campus.edu', 'first_name': 'Bob', 'last_name': 'Jones'})
        student2.set_password('testpass123')
        student2.save()

        # 2. CANTEEN
        c1, _ = Canteen.objects.get_or_create(name='Main Cafeteria', defaults={'location': 'North Wing', 'description': 'Serves everything', 'opening_hours': '8 AM - 8 PM'})
        c2, _ = Canteen.objects.get_or_create(name='Coffee Shop', defaults={'location': 'Library First Floor', 'description': 'Coffee, tea, and snacks', 'opening_hours': '10 AM - 11 PM'})
        Feedback.objects.get_or_create(canteen=c1, student=student1, defaults={'comment': 'Great food!', 'rating': 5})

        # 3. GUESTROOM
        r1, _ = GuestRoom.objects.get_or_create(room_number='101', defaults={'capacity': 2, 'description': 'Standard double room', 'amenities': 'AC, TV, Wi-Fi'})
        r2, _ = GuestRoom.objects.get_or_create(room_number='102', defaults={'capacity': 2, 'description': 'Standard double room', 'amenities': 'AC, TV, Wi-Fi'})
        r3, _ = GuestRoom.objects.get_or_create(room_number='201', defaults={'capacity': 4, 'description': 'Family Suite', 'amenities': 'AC, 2x TV, Wi-Fi, Mini-fridge'})

        booking_start = timezone.now().date() + datetime.timedelta(days=2)
        booking_end = booking_start + datetime.timedelta(days=2)
        Booking.objects.get_or_create(user=student1, room=r1, guest_name='Parents', defaults={'guest_details': 'Visiting for weekend', 'check_in': booking_start, 'check_out': booking_end, 'status': 'approved'})

        # 4. PARTNERFI (Project Finder)
        pi1, _ = ProjectInterest.objects.get_or_create(student=student1, course='Machine Learning', defaults={'interest_description': 'Looking for a partner to build a facial recognition system using OpenCV/Tensorflow.', 'is_closed': False})
        pi2, _ = ProjectInterest.objects.get_or_create(student=student2, course='Web Development', defaults={'interest_description': 'Need help building a Django backend for my React ecommerce store.', 'is_closed': False})

        # 5. HELPGROUP (Discussions)
        dp1, _ = DiscussionPost.objects.get_or_create(student=student1, course='Algorithms', title='Help with DP problem', defaults={'message': 'Can someone explain how to memoize the fibonacci sequence efficiently?'})
        Reply.objects.get_or_create(post=dp1, student=student2, defaults={'message': 'Sure! You just use an array to store previously computed values so you avoid re-computing them.'})

        # 6. BUGGY (Analytics/Timetable)
        today = timezone.now().strftime('%A')
        TimetableEntry.objects.get_or_create(student=student1, course='CS101', day_of_week=today[:3].title(), defaults={'start_time': datetime.time(9, 0), 'end_time': datetime.time(10, 30), 'location': 'LT-1'})

        # 7. WELLNESS
        wq, _ = WellnessQuery.objects.get_or_create(student=student2, defaults={'description': 'Feeling a bit stressed about finals.', 'status': 'open'})
        wq2, _ = WellnessQuery.objects.get_or_create(student=student1, defaults={'description': 'Need guidance on career paths', 'status': 'open'})
        CounsellingSession.objects.get_or_create(student=student1, query=wq2, preferred_date=timezone.now().date() + datetime.timedelta(days=3), preferred_slot='morning', defaults={'status': 'pending'})

        # 8. ATTENDANCE
        target_attendance = 0.85
        start_date = timezone.now().date() - datetime.timedelta(days=30)
        CourseCriteria.objects.get_or_create(course='MATH201', defaults={'min_attendance_pct': 85})
        AttendanceRecord.objects.filter(student=student1, course='MATH201').delete()
        for d in range(30):
            dt = start_date + datetime.timedelta(days=d)
            if dt.weekday() != 6:
                AttendanceRecord.objects.create(student=student1, course='MATH201', date=dt, status='present' if random.random() < target_attendance else 'absent')

        # 9. PROJECTEXT (Repo)
        Project.objects.get_or_create(title='Sample ML Project', domain='AI', defaults={'description': 'Facial recognition project', 'github_link': 'https://github.com/sample/repo', 'uploaded_by': student1})

        self.stdout.write(self.style.SUCCESS("✅ All mock data hardcoded and seeded successfully! You can log in as admin1, teacher1, student1, or student2 (all password: 'testpass123')."))
