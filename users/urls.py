from django.urls import path
from . import views


urlpatterns = [
    path('', views.ListUsersView.as_view(), name='users-list'),
]
