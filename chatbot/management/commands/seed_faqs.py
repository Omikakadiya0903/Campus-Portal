from django.core.management.base import BaseCommand
from chatbot.models import FAQEntry


SEED_FAQS = [
    # ── Wellness ──────────────────────────────────────────────────────────────
    {
        'module': 'wellness',
        'question': 'how do I submit a wellness query or mental health concern',
        'answer': 'The Student Wellness Centre (SWC) lets you submit wellness queries and book counselling sessions. '
                  'Go to <strong>Wellness Centre</strong> in the sidebar, fill in your concern, and optionally pick a date and time slot for a session.',
    },
    {
        'module': 'wellness',
        'question': 'how do I book a counselling session appointment',
        'answer': 'Visit <strong>Wellness Centre → Submit Query</strong>. Fill in your description and pick a preferred date and time slot (e.g. 10:00–11:00). '
                  'A teacher will confirm or suggest an alternative.',
    },
    {
        'module': 'wellness',
        'question': 'what time slots are available for counselling',
        'answer': 'Available counselling slots are: 9:00–10:00, 10:00–11:00, 11:00–12:00, 14:00–15:00, 15:00–16:00, 16:00–17:00.',
    },
    {
        'module': 'wellness',
        'question': 'how do I cancel or edit a counselling session',
        'answer': 'Go to <strong>Wellness Centre → Session History</strong>. You can edit or cancel any session that is still in "Requested" or "Confirmed" status.',
    },
    # ── PYQs ──────────────────────────────────────────────────────────────────
    {
        'module': 'pyqs',
        'question': 'where can I find previous year question papers pyq',
        'answer': 'The <strong>PYQs Portal</strong> has previous year question papers. '
                  'Filter by Program (BTech/MTech), Course ID, Semester, and Year to find exactly what you need.',
    },
    {
        'module': 'pyqs',
        'question': 'how do I upload a question paper',
        'answer': 'Go to <strong>PYQs Portal → Upload Paper</strong>. Fill in the course, subject, semester, and year, then attach the PDF file.',
    },
    # ── Attendance ─────────────────────────────────────────────────────────────
    {
        'module': 'attendance',
        'question': 'how do I check my attendance percentage',
        'answer': 'Open <strong>Attendance</strong> from the sidebar. Your course-wise attendance percentage is shown with a colour-coded bar — green (≥75%), yellow (60–74%), red (<60%).',
    },
    {
        'module': 'attendance',
        'question': 'what happens if my attendance falls below 75 percent detainment',
        'answer': 'You need ≥75% attendance to avoid detainment. If you fall below, a ⚠️ Low Attendance alert appears on your dashboard. '
                  'Your dashboard also shows how many classes you can still afford to miss.',
    },
    {
        'module': 'attendance',
        'question': 'how do I add or edit an attendance record',
        'answer': 'Go to <strong>Attendance → Add Record</strong>. Select the course, date, and status (Present/Absent). '
                  'You can also edit or delete individual records from the input page.',
    },
    # ── Buggy ──────────────────────────────────────────────────────────────────
    {
        'module': 'buggy',
        'question': 'what is buggy analytics campus transportation timetable',
        'answer': 'The <strong>Buggy Analytics</strong> module uses student timetable data to predict peak travel hours. '
                  'Enter your class schedule and the system generates hour-wise buggy demand charts to help campus transport planning.',
    },
    # ── Guest Rooms ────────────────────────────────────────────────────────────
    {
        'module': 'guestroom',
        'question': 'how do I book a guest room reservation',
        'answer': 'Go to <strong>Guest Rooms</strong> in the sidebar. Check availability, fill in guest details and check-in/check-out dates, then submit your booking.',
    },
    {
        'module': 'guestroom',
        'question': 'how do I view my guest room bookings',
        'answer': 'Visit <strong>Guest Rooms → My Bookings</strong> to see all your past and upcoming room reservations.',
    },
    # ── Canteen ────────────────────────────────────────────────────────────────
    {
        'module': 'canteen',
        'question': 'how do I find canteen information menu rating feedback',
        'answer': 'Open <strong>Canteen</strong> in the sidebar to browse all campus canteens, view their details, and submit ratings or feedback.',
    },
    # ── Help Group ─────────────────────────────────────────────────────────────
    {
        'module': 'helpgroup',
        'question': 'how do I ask a question discussion forum peer learning',
        'answer': 'The <strong>Peer Learning (Help Group)</strong> module lets you create discussion threads by course. '
                  'Go to Peer Learning, click "New Post", pick your course, write your question, and fellow students can reply.',
    },
    # ── Partner Finder ─────────────────────────────────────────────────────────
    {
        'module': 'partnerfi',
        'question': 'how do I find a project partner teammate',
        'answer': 'Use the <strong>Project Partner Finder</strong>. Post your project interest (course + description) or search existing posts. '
                  'Send a partner request to a student whose interest matches yours.',
    },
    # ── Project Repository ─────────────────────────────────────────────────────
    {
        'module': 'projectext',
        'question': 'where can I find past student projects repository',
        'answer': 'The <strong>Project Repository</strong> contains past student projects. '
                  'Browse by domain, view descriptions, GitHub links, and PDFs. You can also upload your own project.',
    },
    # ── Accounts / General ─────────────────────────────────────────────────────
    {
        'module': 'accounts',
        'question': 'how do I register create a new account',
        'answer': 'Click <strong>Register</strong> on the login page. Enter your name, email, username, and password. '
                  'Students must provide a valid Student ID (format: 24M0789). Teachers select the Teacher role.',
    },
    {
        'module': 'accounts',
        'question': 'I forgot my password how do I login',
        'answer': 'Contact your system administrator to reset your password. Use your institutional username on the Login page.',
    },
    {
        'module': 'general',
        'question': 'hello hi hey greetings',
        'answer': '👋 Hello! I\'m your Campus Assistant. Ask me about any module — Wellness, PYQs, Attendance, Buggy, Guest Rooms, Canteen, Peer Learning, Partner Finder, or Projects. Type <code>help</code> for a full list!',
    },
    {
        'module': 'general',
        'question': 'help what can you do list of features',
        'answer': 'I can help you with: '
                  '<br>• 🧠 <strong>Wellness Centre</strong> — wellness queries & counselling sessions'
                  '<br>• 📄 <strong>PYQs Portal</strong> — previous year question papers'
                  '<br>• ✅ <strong>Attendance</strong> — track & analyse course attendance'
                  '<br>• 🚗 <strong>Buggy Analytics</strong> — campus transport demand'
                  '<br>• 🏨 <strong>Guest Rooms</strong> — room bookings'
                  '<br>• 🍔 <strong>Canteen</strong> — listings & feedback'
                  '<br>• 💬 <strong>Peer Learning</strong> — discussion forums'
                  '<br>• 🤝 <strong>Partner Finder</strong> — find project teammates'
                  '<br>• 📦 <strong>Project Repository</strong> — browse past projects',
    },
]


class Command(BaseCommand):
    help = 'Seed the FAQEntry table with default campus portal FAQ entries'

    def handle(self, *args, **kwargs):
        created_count = 0
        skipped_count = 0

        for entry in SEED_FAQS:
            obj, created = FAQEntry.objects.get_or_create(
                question=entry['question'],
                defaults={
                    'answer': entry['answer'],
                    'module': entry['module'],
                    'is_active': True,
                }
            )
            if created:
                created_count += 1
                self.stdout.write(self.style.SUCCESS(f"  ✅ Created: [{entry['module']}] {entry['question'][:50]}"))
            else:
                skipped_count += 1

        self.stdout.write(self.style.SUCCESS(
            f"\n🎉 Done! Created {created_count} FAQ entries, skipped {skipped_count} (already exist)."
        ))
