from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import GuestRoom, Booking

@login_required
def availability(request):
    rooms = GuestRoom.objects.all()
    check_in = request.GET.get('check_in', '')
    check_out = request.GET.get('check_out', '')
    available_rooms = rooms
    if check_in and check_out:
        booked_ids = Booking.objects.filter(
            status__in=['approved', 'pending'], check_in__lt=check_out, check_out__gt=check_in
        ).values_list('room_id', flat=True)
        available_rooms = rooms.exclude(pk__in=booked_ids)
    return render(request, 'guestroom/availability.html', {
        'rooms': rooms, 'available_rooms': available_rooms,
        'check_in': check_in, 'check_out': check_out,
    })

@login_required
def book_room(request, pk):
    room = get_object_or_404(GuestRoom, pk=pk)
    if request.method == 'POST':
        guest_name = request.POST.get('guest_name')
        guest_details = request.POST.get('guest_details')
        check_in = request.POST.get('check_in')
        check_out = request.POST.get('check_out')
        Booking.objects.create(user=request.user, room=room, guest_name=guest_name,
            guest_details=guest_details, check_in=check_in, check_out=check_out)
        messages.success(request, '✅ Booking request submitted! Wait for admin approval.')
        return redirect('guestroom:my_bookings')
    return render(request, 'guestroom/book.html', {'room': room})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'guestroom/my_bookings.html', {'bookings': bookings})

@login_required
def admin_dashboard(request):
    if request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'Access denied.')
        return redirect('accounts:dashboard')
    bookings = Booking.objects.all().order_by('-created_at')
    if request.method == 'POST':
        booking_id = request.POST.get('booking_id')
        action = request.POST.get('action')
        booking = get_object_or_404(Booking, pk=booking_id)
        if action in ('approved', 'rejected'):
            booking.status = action
            booking.save()
            messages.success(request, f'Booking {action}!')
        return redirect('guestroom:admin_dashboard')
    return render(request, 'guestroom/admin_dashboard.html', {'bookings': bookings})

@login_required
def cancel_booking(request, pk):
    booking = get_object_or_404(Booking, pk=pk)
    if booking.user == request.user and booking.status in ['pending', 'approved']:
        booking.delete()
        messages.success(request, '✅ Booking cancelled successfully.')
    else:
        messages.error(request, 'You cannot cancel this booking.')
    return redirect('guestroom:my_bookings')

@login_required
def add_room(request):
    if request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'Access denied.')
        return redirect('accounts:dashboard')
    
    if request.method == 'POST':
        room_number = request.POST.get('room_number')
        capacity = request.POST.get('capacity')
        description = request.POST.get('description')
        amenities = request.POST.get('amenities')
        GuestRoom.objects.create(
            room_number=room_number, capacity=capacity, 
            description=description, amenities=amenities
        )
        messages.success(request, f'✅ Room {room_number} added to the system!')
        return redirect('guestroom:availability')
    return render(request, 'guestroom/add_room.html')

@login_required
def delete_room(request, pk):
    if request.user.role not in ('admin', 'teacher'):
        messages.error(request, 'Access denied.')
        return redirect('accounts:dashboard')
        
    room = get_object_or_404(GuestRoom, pk=pk)
    room_num = room.room_number
    room.delete()
    messages.success(request, f'✅ Room {room_num} deleted.')
    return redirect('guestroom:availability')
