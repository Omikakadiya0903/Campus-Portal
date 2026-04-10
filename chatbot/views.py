from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
import json

CAMPUS_FAQ = {
    'wellness': 'The Student Wellness Centre (SWC) allows you to submit wellness queries and book counselling sessions. Go to Wellness Centre in the sidebar.',
    'counselling': 'You can book a counselling session by visiting the Wellness Centre module and filling out the query form with your preferred date and time slot.',
    'pyq': 'The PYQs Portal lets you upload, browse, and download previous year question papers filtered by course, subject, and semester.',
    'previous year': 'Visit PYQs Portal to find previous year question papers for your subjects. You can filter by course and semester.',
    'attendance': 'Check your attendance percentage and get low-attendance alerts in the Attendance module. You need ≥75% attendance to avoid detainment.',
    'buggy': 'The Buggy system analyses timetable data to predict peak travel hours. Enter your timetable to contribute to analytics.',
    'guest room': 'You can book a guest room by visiting the Guest Rooms section. Fill in guest details and check-in/check-out dates.',
    'canteen': 'Browse campus canteens, view their details, and submit feedback/ratings in the Canteen module.',
    'discussion': 'The Peer Learning (Help Group) module lets students create discussion threads by course and help each other.',
    'partner': 'The Project Partner Finder helps you find students interested in the same project area. Post your interest or search by course.',
    'project': 'The Project Repository contains past student projects. You can browse, view, and build upon them.',
    'login': 'You can log in using your institutional username and password. Use the Login page at the home URL.',
    'register': 'New users can click Register on the login page to create an account as a student, counsellor, or admin.',
    'dashboard': 'After logging in, you are redirected to your dashboard which shows your personalised stats and quick actions.',
    'chatbot': 'I am the Campus Assistant! Ask me about any feature on this portal and I will guide you.',
    'hello': 'Hello! I am your Campus Assistant 🤖. How can I help you today?',
    'hi': 'Hi there! 👋 Ask me about any campus service or module and I will guide you.',
    'help': 'I can help you with: Wellness Centre, PYQs Portal, Attendance, Buggy Analytics, Guest Rooms, Canteen, Peer Learning, Partner Finder, Project Repository, and general platform navigation.',
}

def get_bot_response(user_input):
    user_input_lower = user_input.lower()
    for key, response in CAMPUS_FAQ.items():
        if key in user_input_lower:
            return response
    return "I am not sure about that. Try asking about: Wellness, PYQs, Attendance, Buggy, Guest Rooms, Canteen, Discussion, Partner Finder, or Projects. Type 'help' for a full list."

@login_required
def chat_view(request):
    return render(request, 'chatbot/chat.html')

@login_required
def chat_api(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_msg = data.get('message', '')
        response = get_bot_response(user_msg)
        return JsonResponse({'response': response})
    return JsonResponse({'error': 'Invalid method'}, status=405)
