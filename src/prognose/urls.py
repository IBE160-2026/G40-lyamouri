"""URL routes (AD-11). Slugs are Norwegian."""

from django.urls import path

from web import views

urlpatterns = [
    path("", views.login, name="login"),
    path("logg-ut/", views.logout, name="logout"),
    path("produkter/", views.product_overview, name="products"),
    path("produkter/<str:product_number>/", views.product_screen, name="product"),
    path("innstillinger/", views.settings_page, name="settings"),
    path(
        "innstillinger/uvanlige-uker/",
        views.unusual_weeks_switch,
        name="unusual_weeks",
    ),
]
