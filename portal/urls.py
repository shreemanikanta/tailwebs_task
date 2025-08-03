from django.urls import path
from portal.views import register, login, home_view

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('home/', home_view, name='home'),
]