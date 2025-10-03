import base64
import json
import secrets

from asgiref.sync import async_to_sync
from channels.generic.websocket import WebsocketConsumer
from django.core.files.base import ContentFile
from django.db.models import Q

from chat.models import Conversation, Message
from chat.seriializers import MessageSerializer


class ChatConsumer(WebsocketConsumer):

    def connect(self):
        print("Connected")
        self.other_user_id = int(self.scope['url_route']['kwargs']['user_id'])
        self.user = self.scope['user']

        conversation = Conversation.objects.filter(
            Q(initiator=self.user, receiver_id=self.other_user_id) |
            Q(initiator_id=self.other_user_id, receiver=self.user)
        ).first()

        if not conversation:
            conversation = Conversation.objects.create(
                initiator=self.user,
                receiver_id=self.other_user_id
            )

        self.conversation = conversation
        self.room_group_name = f'chat_{conversation.id}'

        async_to_sync(self.channel_layer.group_add)(
            self.room_group_name,
            self.channel_name
        )
        self.accept()

    def disconnect(self, close_code):

        async_to_sync(self.channel_layer.group_discard)(
            self.room_group_name,
            self.channel_name
        )

    def receive(self, text_data=None, bytes_data=None):

        text_data_json = json.loads(text_data)

        chat_type = {"type": "chat_message"}

        return_dict = {**chat_type, **text_data_json}

        async_to_sync(self.channel_layer.group_send)(
            self.room_group_name,
            return_dict
        )

    def chat_message(self, event):
        text_data_json = event.copy()
        text_data_json.pop('type')

        message, attachment = (
            text_data_json['message'],
            text_data_json.get('attachment')
        )

        conversation = self.conversation
        sender = self.scope['user']

        if attachment:
            file_str, file_ext = attachment['data'], attachment['format']
            file_data = ContentFile(
                base64.b64decode(file_str),
                name=f'{secrets.token_hex(8)}.{file_ext}'
            )
            _message = Message.objects.create(
                sender=sender,
                attachment=file_data,
                text=message,
                conversation_id=conversation
            )

        else:
            _message = Message.objects.create(
                sender=sender,
                text=message,
                conversation_id=conversation
            )
        serializer = MessageSerializer(_message)

        self.send(text_data=json.dumps(serializer.data))

