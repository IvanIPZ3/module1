from deep_translator import GoogleTranslator
from math import pi

def translate_text(text, lang):
    try:
        return GoogleTranslator(source='auto', target=lang).translate(text)
    except Exception:
        return text 

def calculate_areas(a, r):
    square_area = a ** 2
    circle_area = pi * (r ** 2)

    if square_area > circle_area:
        comparison = "Площа квадрата більша."
    elif square_area < circle_area:
        comparison = "Площа кола більша."
    else:
        comparison = "Площі рівні."

    return square_area, circle_area, comparison
