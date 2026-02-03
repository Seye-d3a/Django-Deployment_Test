from django import template

register = template.Library()

def cut(value,arg):
    """
    Docstring for cut

    :param value: Description
    :param arg: Description

    This cuts out all values of "arg" from the string
    """
    return value.replace(arg,'')

#register it
register.filter('remove',cut)