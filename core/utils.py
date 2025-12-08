from rest_framework import response
from .models import Product
import requests

def getProducts():
  products = Product.objects.all()
  url = "http://127.0.0.1:8000/products/"
  response = requests.get(url=url)
  data = response.json()
  products, origin_keys = customProductList(data)
  context = {
    "products": products,
    "origin_keys": origin_keys
  }
  return context

def customProductList(data):
  products = {}
  for item in data:
    item_name = str(item["name"])
    words = item_name.split(' ')
    name = ''
    counter = 0
    
    while counter <= len(words)-2:
      name = name + ' ' + words[counter]
      counter += 1
      name = name.lstrip()
    
    if name == 'Tigernut':
      name = 'Creamy'
    id = {"25cl":0, "50cl":1}
    try:
      if '50cl' in item_name:
        for key,value in products.items():
          if name == value["name"]:
            products[key]['price']['50cl'] = item["price"]
            products[key]['stock']['50cl'] = item["stock"]
            products[key]['month_sale']['50cl'] = item["total_sold"]
      else:
        price = {"25cl":item["price"]}
        stock = {"25cl":item["stock"]}
        month_sale = {"25cl":item["total_sold"]}
        products[data.index(item)] = {"name":name,"price":price, "stock": stock, "month_sale":month_sale, "id":id}        
    except Exception as e:
      print(str(e))
  # print(products)
  origin_keys = []
  i = 0
  while i <= (len(data)/2)-1:
    origin_keys.append(i)
    i += 1
  return products, origin_keys

# function to confirm order

def confirmProducts(cart, page):
  order_total = 0
  for key, value in cart.items():
    name = value["name"]
    print(name)
    size = value["size"]
    quantity = value["quantity"]
    print("quantity")
    product = str(name) + ' ' + str(size)
    print(product)
    if Product.objects.filter(name=product).exists():
      product= Product.objects.get(name=product)
      if str(page) != 'pre-order':
        if int(quantity) > product.stock:
          return response.Response({"Invalid order":"quantity greater than stock"})
        else:
          total = product.price * int(quantity)
          order_total += total              
      else:
        if int(quantity) > 100:
          return response.Response({"Invalid order":"quantity greater than permitted amount"}) 
        else:               
          total = product.price * int(quantity)
          order_total += total                
    else:
        return response.Response({"Invalid order"}, status=400) 
    print(order_total)
  return order_total