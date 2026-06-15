# from django.urls import path
# from . import views

# app_name = "pages"

# urlpatterns = [
#     path("hakkimda/", views.about, name="about"),
# ]






from django.urls import path
from . import views
from django.shortcuts import redirect

app_name = "pages"

urlpatterns = [
    path("hakkimda/", views.about, name="about"),
    path("contact/", lambda request: redirect('pages:about'), name="contact"),
]
