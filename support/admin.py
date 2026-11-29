from django.contrib import admin
from .models import Conversation, Auditlog, Message


# Register your models here.
admin.site.register(Conversation)
admin.site.register(Auditlog)
admin.site.register(Message)
