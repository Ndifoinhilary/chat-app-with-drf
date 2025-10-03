from django.contrib.auth import get_user_model
from django.db import models

# Create your models here.

User = get_user_model()

class Conversation(models.Model):
    initiator = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        related_name='convo_starter',
        null=True,
    )
    receiver = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        related_name='convo_participant',
        null=True,
    )

    start_time = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return f'{self.initiator} -> {self.receiver}'



class Message(models.Model):
    sender = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        related_name='message_sender',
        null=True,
    )

    text = models.TextField(
        blank=True,
        null=True,
        verbose_name='Message text',
        max_length=500,
    )

    attachment = models.FileField(
        blank=True,
        null=True,
        verbose_name='Attachment',
        upload_to='attachments',
    )

    conversation_id = models.ForeignKey(
        Conversation,
        on_delete=models.CASCADE,
    )
    timestamp = models.DateTimeField(auto_now_add=True)


    class Meta:
        ordering = ['-timestamp']


    def __str__(self):
        return f'{self.sender} -> {self.conversation_id}'