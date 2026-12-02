from django.urls import path
from massanger.views import home,about_user


urlpatterns = [
    path("", home),
    path("about/", about_user),
]
