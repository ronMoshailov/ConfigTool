import re


def clean_text(text):
    """
    This method clear any non-letter.

    :param text: text to clean
    :return: the cleaned text
    """
    return re.sub(r'[^A-Za-z0-9א-ת]', '', text)

def set_property(class_name, value_name, item_list):
    """
    This method set property to objects.

    :param class_name: class name
    :param value_name: value name
    :param item_list: list of objects to set property
    :return: None
    """
    for item in item_list:
        item.setProperty(class_name, value_name)

def get_space(min_value, max_value, my_string):
    return " " * max(min_value, max_value+1 - len(str(my_string)))

