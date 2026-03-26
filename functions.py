import math
from deep_translator import GoogleTranslator


UK_TEXTS = {
    "input_a": "Введіть координати точки A (x, y): ",
    "input_b": "Введіть координати точки B (x, y): ",
    "input_lang": "Введіть мову інтерфейсу: ",
    "saved": "Дані збережено в файл MyData",
    "language_name": "Українська",
    "language": "Мова",
    "point_a": "Координати точки A (x, y)",
    "point_b": "Координати точки B (x, y)",
    "distance_a": "Відстань до точки A",
    "distance_b": "Відстань до точки B",
    "a_bigger": "Відстань до точки A більша!",
    "b_bigger": "Відстань до точки B більша!",
    "equal": "Відстані до точок A і B однакові!",
    "enter_two_numbers": "Потрібно ввести рівно 2 числа через пробіл."
}


def normalize_language(lang):
    if not isinstance(lang, str):
        return "uk"

    lang = lang.strip().lower()

    if lang in ("uk", "ua"):
        return "uk"
    if lang == "en":
        return "en"
    if lang in ("zh", "cn", "zh-cn", "ch"):
        return "zh-CN"

    return "uk"


def get_distance(x, y):
    return math.sqrt(x * x + y * y)


_cache = {}


def translate(lang, key):
    lang = normalize_language(lang)

    if key == "language_name":
        if lang == "uk":
            return "Українська"
        if lang == "en":
            return "English"
        if lang == "zh-CN":
            return "中文"

    base_text = UK_TEXTS[key]

    if lang == "uk":
        return base_text

    cache_key = (lang, key)
    if cache_key in _cache:
        return _cache[cache_key]

    try:
        translated = GoogleTranslator(source="uk", target=lang).translate(base_text)
        _cache[cache_key] = translated
        return translated
    except Exception:
        return base_text