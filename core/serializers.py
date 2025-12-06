from rest_framework import serializers
from .models import OrderItem, Product, Order


class ProductsSerializer(serializers.ModelSerializer):
  total_sold = serializers.SerializerMethodField()

  def get_total_sold(self, obj):
    order_items = obj.items.all()
    return sum(order_item.quantity for order_item in order_items)

  class Meta:
    model = Product
    fields = (
      'name',
      'price',
      'stock',
      'total_sold'
    )


class OrderItemSerializer(serializers.ModelSerializer):
  product_name = serializers.CharField(source='product.name')
  product_price = serializers.IntegerField(source='product.price')
  class Meta:
    model = OrderItem
    fields = ('product_name','product_price','quantity','get_total')


class OrderSerializer(serializers.ModelSerializer):
  items = OrderItemSerializer(many=True, read_only=True)
  total_price = serializers.SerializerMethodField()

  def get_total_price(self,obj):
    orderitems = obj.items.all()
    total = sum([i.get_total for i in orderitems])
    return total
  
  class Meta:
    model = Order
    fields = ('items', 'order_id', "client", 'email','status','total_price', 'created_at')

    
    
