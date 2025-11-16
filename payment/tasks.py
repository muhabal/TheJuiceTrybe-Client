from celery import shared_task
from core.models import *
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.conf import settings

@shared_task(name='create_order')
def create_order(name, email, cart):
  order = Order.objects.create(client=name, email=email)
  for key,value in cart.items():
    item_name = value["name"]
    item_size = value["size"]
    item_quantity = int(value["quantity"])
    db_name = str(item_name) + ' '+str(item_size)
    print(db_name)
    try:
      product = Product.objects.get(name = db_name)
      orderitem = OrderItem.objects.create(product=product, order = order, quantity = item_quantity)
    except Exception as e:
      print(str(e)) 
  send_confirmationEmail(email,name,order)     
  return "Order Created!"

@shared_task(name='send_email')
def send_confirmationEmail(email,name,order):
  orderitems = order.items.all()
  context = {
    'name': name,
    'items': orderitems,
    'order':order
  }
  subject = "Your JuiceTrybe Order Receipt"
  body = render_to_string('receipt/email_receipt.html', context)
  email = EmailMessage(subject, body, from_email=settings.EMAIL_HOST_USER, to=[email])
  email.content_subtype = "html"
  email.send()
  return "email has been sent"