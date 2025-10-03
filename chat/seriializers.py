from rest_framework import serializers
from users.serializers import UserSerializer
from .models import Conversation, Message




class MessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = Message
        exclude = ['conversation_id']


class ConversationListSerializer(serializers.ModelSerializer):

    initiator = UserSerializer()

    receiver = UserSerializer()

    last_message = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ['id', 'initiator', 'receiver', 'last_message']

    def get_last_message(self, obj):

        message = obj.message_set.first()

        if message:

            return MessageSerializer(obj=message)

        return None


class ConversationSerializer(serializers.ModelSerializer):

    initiator = UserSerializer()

    receiver = UserSerializer()

    message = MessageSerializer(many=True)

    class Meta:
        model = Conversation
        fields = ['id', 'initiator', 'receiver', 'message']