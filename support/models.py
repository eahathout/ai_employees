from django.db import models
from orders.models import Order
from django.contrib.auth.models import User
# Create your models here.


class Conversation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="conversations")
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="conversations")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.user.username} - Order #{self.order.id} ({self.created_at.strftime('%Y-%m-%d %H:%M:%S')})"

    @property
    def is_manager_involved(self):
        return Auditlog.objects.filter(conversation=self, event_type="manager").exists()
    
    @property
    def is_risk_involved(self):
        return Auditlog.objects.filter(conversation=self, event_type="risk").exists()

class Message(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="messages")
    
    role = models.CharField(max_length=50, choices=[
        ("user", "User"),
        ("assistant", "Assistant"),
    ])
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.role}: {self.content[:50]}..."



class Auditlog(models.Model):
    conversation = models.ForeignKey(Conversation, on_delete=models.CASCADE, related_name="auditlogs") 
    event_type = models.CharField(max_length=50, choices=[
        ("support", "Support Agent"),
        ("tool_call", "Tool Call"),
        ("tool_result", "Tool Result"),
        ("manager", "Manager Agent"),
        ("risk", "Risk Agent"),
        ("final", "Final Reply"),
    ])
    
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.event_type}: {self.message[:50]}..."
