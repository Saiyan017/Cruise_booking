from django.shortcuts import render , get_object_or_404 , redirect
from .models import Cruise , Booking

def view_cruise(request):
    cruises = Cruise.objects.all()

    context = {
        "cruises": cruises
    }

    return render(
        request,
        "cruise_list.html",
        context
    )
    
def booking(request, id):

    cruise = get_object_or_404(
        Cruise,
        id=id
    )

    booked_passengers = sum(
        booking.total_passengers
        for booking in cruise.bookings.all()
    )

    available_capacity = (
        cruise.capacity -
        booked_passengers
    )

    return render(
        request,
        "cruise_book.html",
        {
            "cruise": cruise,
            "booked_passengers": booked_passengers,
            "available_capacity": available_capacity,
        }
    )


def create_booking(request, id):

    cruise = get_object_or_404(
        Cruise,
        id=id
    )


    if request.method == "POST":

        adults = int(
            request.POST.get(
                "adults",
                0
            )
        )

        children = int(
            request.POST.get(
                "children",
                0
            )
        )


        total_passengers = (
            adults + children
        )


        # Get already booked passengers

        booked_passengers = sum(
            booking.total_passengers
            for booking in cruise.bookings.all()
        )


        # Calculate available capacity

        available_capacity = (
            cruise.capacity -
            booked_passengers
        )


        # Capacity validation

        if total_passengers > available_capacity:

            return render(
                request,
                "cruises/booking.html",
                {
                    "cruise": cruise,
                    "available_capacity":
                        available_capacity,
                    "error":
                        f"Only {available_capacity} "
                        f"passenger(s) are available."
                }
            )


        # Continue booking...

        Booking.objects.create(

            cruise=cruise,

            adults=adults,

            children=children,

            total_passengers=
                total_passengers,

            total_price=0

        )


        return redirect(
            "booking_success"
        )


    return redirect(
        "booking",
        id=id
    )