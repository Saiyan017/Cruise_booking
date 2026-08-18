
from django.urls import path
from . import views

urlpatterns = [
    path('',views.view_cruise, name="view_cruise"),
    path(
        "booking/<int:id>/",
        views.booking,
        name="booking"
    ),
    path(
        "booking/<int:id>/create/",
        views.create_booking,
        name="create_booking"
    ),
    path(
    "apply-promotion/",
    views.apply_promotion,
    name="apply_promotion"
),
]
