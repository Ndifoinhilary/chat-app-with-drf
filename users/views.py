from django.contrib.auth import get_user_model
from rest_framework import permissions
from rest_framework.generics import ListAPIView

from users.serializers import UserSerializer

# Create your views here.

User = get_user_model()


class ListUsersView(ListAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)
