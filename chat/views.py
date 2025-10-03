from django.contrib.auth import get_user_model
from django.db.models import Q
from django.shortcuts import render, redirect
from django.urls import reverse
from rest_framework import permissions
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.response import Response

from chat.models import Conversation
from chat.seriializers import ConversationSerializer, ConversationListSerializer

# Create your views here.

User = get_user_model()


@api_view(['POST'])
@permission_classes([permissions.IsAuthenticated])
def start_conversation(request):
    data = request.data
    email = data.pop('email')
    try:
        participant = User.objects.get(email=email)

    except Conversation.DoesNotExist:
        return Response(
            {
                'message': 'You can not chat with a non-existent user.',
                'status': 404,
            }
        )

    conversation = Conversation.objects.filter(
        Q(initiator=participant, receiver=request.user) |
        Q(initiator=request.user, receiver=participant)
    )
    if  conversation.exists():
        return  redirect(reverse('get_conversation', kwargs={'conversation_id': conversation.first().id}))
    else:
        conversation = Conversation.objects.create(
            initiator=request.user,
            receiver=participant,
        )
        return Response(ConversationSerializer(conversation).data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def get_conversation(request, conversation_id):
    conversation = Conversation.objects.get(id=conversation_id)
    if not conversation.exists():
        return Response(
            {
                'message': 'Conversation does not exist.',
                'status': 404,
            }
        )
    else:
        serializer = ConversationSerializer(instance=conversation[0])
        return Response(serializer.data)


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def conversations(request):
    conversation_list = Conversation.objects.filter(
        Q(initiator=request.user) |
        Q(receiver=request.user)
    )
    serializer = ConversationListSerializer(instance=conversation_list, many=True)
    return Response(serializer.data)