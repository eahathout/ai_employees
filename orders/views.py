from django.shortcuts import render
from django.http import HttpResponse
from .models import Order
from support.models import Conversation
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
# Create your views here.
@login_required
def orders_list(request):
    orders = Order.objects.filter(user=request.user)
    context = {
        "orders": orders
    }
    return render(request, "orders_list.html", context)

def order_detail(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    refunds = order.refund_requests.all()

    try:
        conversation = Conversation.objects.get(user=request.user, order=order)
        previouse_messages = conversation.messages.order_by("created_at")
    except Conversation.DoesNotExist:
        conversation = None
        previouse_messages = []
    context = {
        "order": order,
        "refunds": refunds,
        "conversation": conversation,
        "previouse_messages": previouse_messages
    }
    return render(request, "order_detail.html", context)

def order_create(request):
    return render(request, "order_create.html")