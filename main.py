from functions import get_distance, translate, normalize_language

DATA_FILE = "MyData"


def read_data_from_file():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        lines = [line.strip() for line in file.readlines() if line.strip()]

    if len(lines) != 3:
        raise ValueError("Некоректна кількість рядків у файлі")

    lang = lines[0]

    a_parts = lines[1].split()
    b_parts = lines[2].split()

    if len(a_parts) != 2 or len(b_parts) != 2:
        raise ValueError("Некоректний формат координат")

    x0, y0 = map(float, a_parts)
    x1, y1 = map(float, b_parts)

    return lang, x0, y0, x1, y1


def input_point(prompt, error_message):
    while True:
        raw = input(prompt).strip()
        parts = raw.split()

        if len(parts) != 2:
            print(error_message)
            continue

        try:
            x, y = map(float, parts)
            return x, y
        except ValueError:
            print(error_message)


def save_data_to_file(lang, x0, y0, x1, y1):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        file.write(f"{lang}\n")
        file.write(f"{x0:g} {y0:g}\n")
        file.write(f"{x1:g} {y1:g}\n")


def format_number(value):
    return f"{value:.3f}".replace(".", ",")


def main():
    try:
        lang, x0, y0, x1, y1 = read_data_from_file()
        lang = normalize_language(lang)

        distance_a = get_distance(x0, y0)
        distance_b = get_distance(x1, y1)

        print(f"{translate(lang, 'language')}: {translate(lang, 'language_name')}")
        print(f"{translate(lang, 'point_a')}: {x0:g} {y0:g}")
        print(f"{translate(lang, 'point_b')}: {x1:g} {y1:g}")
        print()
        print(f"{translate(lang, 'distance_a')}: {format_number(distance_a)}")
        print(f"{translate(lang, 'distance_b')}: {format_number(distance_b)}")

        if distance_a > distance_b:
            print(translate(lang, "a_bigger"))
        elif distance_b > distance_a:
            print(translate(lang, "b_bigger"))
        else:
            print(translate(lang, "equal"))

    except (FileNotFoundError, ValueError):
        temp_lang = "uk"

        x0, y0 = input_point(
            translate(temp_lang, "input_a"),
            translate(temp_lang, "enter_two_numbers")
        )
        x1, y1 = input_point(
            translate(temp_lang, "input_b"),
            translate(temp_lang, "enter_two_numbers")
        )
        lang = input(translate(temp_lang, "input_lang")).strip()

        save_data_to_file(lang, x0, y0, x1, y1)
        print(translate(temp_lang, "saved"))


if __name__ == "__main__":
    main()