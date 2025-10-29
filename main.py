import os
import json
from functions import calculate_areas, translate_text

DATA_FILE = "MyData.txt"


def read_data():
    if not os.path.exists(DATA_FILE):
        return None
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return None


def write_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def main():
    data = read_data()

    if not data or not all(k in data for k in ("a", "R", "lang")):
        try:
            a = float(input("Введіть сторону квадрата a: "))
            R = float(input("Введіть радіус кола R: "))
            if a <= 0 or R <= 0:
                raise ValueError
            lang = input("Введіть мову інтерфейсу (напр. uk або en): ").strip().lower()
            data = {"a": a, "R": R, "lang": lang}
            write_data(data)
            print(f"Дані збережено в файл {DATA_FILE}")
        except ValueError:
            print("Некоректне введення даних. Завершення програми.")
        return

    lang = data.get("lang")
    if lang not in ("uk", "en", "fr", "de"):
        lang = "uk"

    a = data["a"]
    R = data["R"]
    square_area, circle_area, comparison = calculate_areas(a, R)

    texts = {
        "lang": "Мова: Українська" if lang == "uk" else "Language: English",
        "a": f"Сторона квадрата a: {a}",
        "R": f"Радіус кола R: {R}",
        "square": f"Площа квадрата: {square_area:.2f}",
        "circle": f"Площа кола: {circle_area:.2f}",
        "result": comparison
    }

    print()
    for t in texts.values():
        print(translate_text(t, lang))


if __name__ == "__main__":
    main()
