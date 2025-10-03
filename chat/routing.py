from django.urls import re_path
from . import consumers

print("ROUTING: Loading websocket_urlpatterns...")

websocket_urlpatterns = [
    re_path(r"ws/chat/(?P<user_id>\w+)/$", consumers.ChatConsumer.as_asgi()),
]

print(f"ROUTING: Loaded patterns: {websocket_urlpatterns}")