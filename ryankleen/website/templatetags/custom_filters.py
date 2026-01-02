from django import template

register = template.Library()

@register.filter
def replace(value, args):
    """Usage: {{ value|replace:'old,new' }}"""
    try:
        old, new = args.split(',')
        return value.replace(old, new)
    except ValueError:
        return value  # If the input format is wrong, return the original value
