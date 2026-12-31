import random
import json

from django.shortcuts import render, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect, JsonResponse
from django.urls import reverse
from django.db import IntegrityError
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.views.decorators.csrf import csrf_exempt

from thefuzz import fuzz

from .models import User, Interest, Event, Wallet, Ticket
from .utils import generate_ticket

# Create your views here.
def index(request):
    events = Event.objects.filter(ticket_quantity__gt=0)

    number_of_random_events = 3

    if len(events) < number_of_random_events:
        random_events = None

    random_events = random.sample(list(events), number_of_random_events)

    return render(request, "ticketly/index.html", {
        "random_events": random_events,
        "events": events
    })


def signup(request):
    if request.method == "GET":
        return render(request, "ticketly/signup.html")
    else:
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]

        if password != confirmation:
            return JsonResponse({"error": "Passwords do not match. Passwords must match"}, status=400)

        try:
            user = User.objects.create_user(username, email, password)
            user.save()
            user_wallet = Wallet.objects.create(owner=user)
            user_wallet.save()
            login(request, user)
            return JsonResponse({"redirect_url": reverse("interests")})
        except IntegrityError:
            return JsonResponse({"error": "Username already taken"}, status=409)


def login_view(request):
    if request.method == "GET":
        return render(request, "ticketly/login.html")
    else:
        username = request.POST["username"]
        password = request.POST["password"]

        if not username or not password:
            return JsonResponse({"error": "Username and password fields are mandatory"}, status=400)

        user = authenticate(request, username=username, password=password)

        if user is None:
            return JsonResponse({"error": "Invalid username and/or password"}, status=401)
        else:
            login(request, user)
            return JsonResponse({"login_page_url": reverse("index")})


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


@login_required
def interests(request):
    if request.method == "GET":
        return render(request, "ticketly/interests.html")
    else:
        selected_interests = request.POST.getlist("interests")
        print("selected interests: ", selected_interests)

        if request.user.is_authenticated:
            request.user.interests.clear()

            for interest_name in selected_interests:
                interest, created = Interest.objects.get_or_create(name=interest_name)
                request.user.interests.add(interest)
                print("Added interest: ", interest.name)

            request.user.save()

        return HttpResponseRedirect(reverse("index"))


@login_required
def create_event(request):
    if request.method == "GET":
        return render(request, "ticketly/create_event.html")
    else:
        title = request.POST["title"]
        description = request.POST["description"]
        date = request.POST["date"]
        event_type = request.POST["event-type"]
        location = request.POST.get("location", "")
        online_platform = request.POST.get("online-platform", "")
        online_url = request.POST.get("online-url", "")
        ticket_price = request.POST["ticket-price"]
        ticket_quantity = request.POST["ticket-quantity"]
        thumbnail = request.FILES.get("thumbnail")

        if not thumbnail:
            thumbnail = "event_thumbnails/default-thumbnail-image.jpg"

        try:
            new_event = Event(
                creator=request.user,
                title=title,
                description=description,
                date=date,
                event_type=event_type,
                location=location,
                online_platform=online_platform,
                online_url=online_url,
                ticket_price=ticket_price,
                ticket_quantity=ticket_quantity,
                thumbnail=thumbnail
            )
            new_event.clean()
            new_event.save()
            return JsonResponse({"redirect_url": reverse("index")})
        except ValidationError as e:
            return JsonResponse({"error": e.message}, status=403)


def get_user(request, id):
    user = get_object_or_404(User, id=id)
    wallet = get_object_or_404(Wallet, owner=id)
    if request.method == "GET":
        events = Event.objects.filter(creator=user)
        tickets = Ticket.objects.filter(user=user)
        return render(request, "ticketly/user.html", {
            "user": user,
            "wallet": wallet,
            "events": events,
            "tickets": tickets
        })
    else:
        # This block of code will be executed when a user wants to update their profile
        new_username = request.POST.get("new_username")
        new_profile_pic = request.FILES.get("new_profile_pic")

        if new_username and User.objects.filter(username=new_username).exists():
            return JsonResponse({"error": "Username is already taken"}, status=400)

        if new_username:
            user.username = new_username

        if new_profile_pic:
            user.profile_pic = new_profile_pic

        user.save()

        return JsonResponse({"message": "Profile updated successfully"})


@csrf_exempt
def event(request, id):
    event = get_object_or_404(Event, id=id)
    if request.method == "GET":
        return render(request, "ticketly/event.html", {
            "event": event
        })
    else:
        # This block of code will be executed when the user wants to buy tickets using Ticketly Wallet
        data = json.loads(request.body)
        purchase_amount = float(data.get("amount"))
        purchase_quantity = int(data.get("quantity"))

        event_creator = event.creator
        if event_creator == request.user:
            return JsonResponse({"error": "Event creator cannot buy the ticket(s) for their own event"}, status=403)

        if event.ticket_quantity >= purchase_quantity:
            event_creator_wallet = Wallet.objects.get(owner=event_creator)
            purchaser_wallet = Wallet.objects.get(owner=request.user)

            if purchaser_wallet.balance < purchase_amount:
                return JsonResponse({"error": "You don't have sufficient balance in your Ticketly Wallet"}, status=400)

            purchaser_wallet.balance -= purchase_amount
            event_creator_wallet.balance += purchase_amount
            purchaser_wallet.save()
            event_creator_wallet.save()

            event.ticket_quantity -= purchase_quantity
            event.save()

            ticket_response = generate_ticket(request, event.id, purchase_amount, "Ticketly Wallet")
            return JsonResponse(ticket_response)
        else:
            return JsonResponse({"error": "Insufficient tickets available"}, status=400)


@csrf_exempt
def card_payment(request):
    if request.method == "POST":
        data = json.loads(request.body)
        purchase_amount = float(data.get("amount"))
        purchase_quantity = int(data.get("quantity"))
        card_number = data.get("card_number")
        cvv = data.get("cvv")
        event_id = int(data.get("event_id"))

        if len(card_number) != 16 or len(cvv) != 3:
            return JsonResponse({"error": "Invalid card details"}, status=400)

        event = get_object_or_404(Event, id=event_id)
        event_creator = event.creator
        if event_creator == request.user:
            return JsonResponse({"error": "Event creator cannot buy the ticket(s) for their own event"}, status=403)

        if event.ticket_quantity >= purchase_quantity:
            event_creator_wallet = Wallet.objects.get(owner=event_creator)
            event_creator_wallet.balance += purchase_amount
            event_creator_wallet.save()

            event.ticket_quantity -= purchase_quantity
            event.save()

            ticket_response = generate_ticket(request, event.id, purchase_amount, "Credit/Debit Card")

            return JsonResponse(ticket_response)
        else:
            return JsonResponse({"error": "Insufficient tickets available"}, status=400)
    else:
        return JsonResponse({"error": "Invalid request method"}, status=405)


def search_events(request):
    THRESHOLD = 70
    if request.method == "GET":
        query = request.GET.get('q', '')
        if query:
            events = Event.objects.all()
            results = []
            for event in events:
                if fuzz.partial_ratio(query.lower(), event.title.lower()) > THRESHOLD:
                    results.append({
                        "title": event.title,
                        "id": event.id,
                        "date": event.date.strftime('%b %d %Y, %I:%M %p')
                    })
            return JsonResponse(results, safe=False)
        else:
            return JsonResponse([], safe=False)
