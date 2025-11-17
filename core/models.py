from django.db import models
import uuid
from datetime import datetime

# Create your models here.

class Product(models.Model):
  name = models.CharField(max_length=50)
  price = models.IntegerField()
  stock= models.IntegerField(blank=True)
  image = models.ImageField(upload_to='product_images')

  def __str__(self):
    return self.name

class Order(models.Model):
  completed = 'COMPLETED'
  pending = 'PENDING'
  STATUS_CHOICES = [
    (pending, 'Pending'),
    (completed, 'Completed')
  ]

  client = models.CharField(max_length=50)
  email = models.EmailField(max_length=50)
  address = models.EmailField(max_length=50, default = '')
  status = models.CharField(choices=STATUS_CHOICES, default=pending)
  order_id = models.UUIDField(primary_key = True, default = uuid.uuid4)
  created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True)

  def __str__(self):
    return f"{self.client}-{self.order_id}"
  
  @property
  def get_total_items(self):
    orderitems = self.items.all()
    total = sum([item.quantity for item in orderitems])
    return total

  @property
  def get_total_cost(self):
    orderitems = self.items.all()
    total = sum([i.get_total for i in orderitems])
    return total


class OrderItem(models.Model):
  product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='items')
  quantity = models.IntegerField()
  order = models.ForeignKey(Order, on_delete = models.CASCADE, related_name='items')

  def __str__(self):
    return (f"{self.product.name}-{self.order.order_id}")

  @property
  def get_total(self):
    total = self.product.price * self.quantity
    return total


