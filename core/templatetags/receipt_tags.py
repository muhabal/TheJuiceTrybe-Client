from django import template

register = template.Library()

@register.filter
def percentage(value, arg):
  try:
    return int(value*arg)
  except (ValueError, TypeError):
    return ''

@register.filter
def invoice_no(value):
  try:
    return(str(value)[0:13])
  except Exception as e:
    print(str(e))
    return ''


@register.filter
def page(value):
  return value[:-1]

@register.filter
def analyticValue(value):
  try:
    str_value = str(value)
    if value>= 1000 and value<10000:
      return (str_value[:1] + "," + str_value[1:])
    elif value>= 10000 and value<100000:
      return (str_value[:2] + "," + str_value[2:])
    elif value>= 100000 and value<1000000:
      return (str_value[:3] + "," + str_value[3:])
    else:
      return value
  except (ValueError, TypeError):
    return ''