from django import template
from insuranceapp.models import *
register = template.Library()

@register.filter(name='to_int')
def to_int(value):
    return int(value)

@register.filter(name="mystrip")
def mystrip(data):
    data = data[1:-1]
    return data

@register.filter(name="get_policy_status")
def get_policy_status(status):
    return STATUS[int(status)-1][1]