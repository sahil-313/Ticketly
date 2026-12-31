from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("signup", views.signup, name="signup"),
    path("login", views.login_view, name="login"),
    path("logout", views.logout_view, name="logout"),
    path("interests", views.interests, name="interests"),
    path("create_event", views.create_event, name="create_event"),
    path("user/<int:id>", views.get_user, name="get_user"),
    path("event/<int:id>", views.event, name="event"),
    path("card_payment", views.card_payment, name="card_payment"),
    path("search-events/", views.search_events, name="search_events")
]
