import requests
from bs4 import BeautifulSoup

# url = "http://quotes.toscrape.com/"
# response = requests.get(url)
# html = response.text

# soup = BeautifulSoup(html, "html.parser")

# links = soup.find_all("a")
# for link in links:
#     href = link.get("href")
#     if href:
#         print(href)

# #Создадим отдельную переменную text, куда будут сохраняться все цитаты
# text = soup.find_all("span", class_="text")

# #Создадим отдельную переменную author, куда будут сохраняться все авторы
# author = soup.find_all("small", class_="author")

# for i in range(len(text)):
#     print(f"Цитата номер {i+1}")
#     print(text[i].text)
#     print(f"Автор цитаты: {author[i].text}\n")

def translate_text(text: str, source: str = "en", target: str = "ru") -> str:
    if not text:
        return text

    try:
        response = requests.get(
            "https://api.mymemory.translated.net/get",
            params={"q": text, "langpair": f"{source}|{target}"},
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        translated = (data.get("responseData") or {}).get("translatedText", "").strip()
        if translated:
            return translated
    except requests.RequestException:
        pass

    return text


def get_english_words() -> dict[str, str] | None:
    url = "https://randomword.com/"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "html.parser")

        word_el = soup.find("div", id="random_word")
        def_el = soup.find("div", id="random_word_definition")
        if not word_el or not def_el:
            return None

        word_en = word_el.get_text(strip=True)
        def_en = def_el.get_text(strip=True)

        word_ru = translate_text(word_en, "en", "ru")
        def_ru = translate_text(def_en, "en", "ru")

        return {
            "word_en": word_en,
            "word_ru": word_ru,
            "definition_ru": def_ru,
        }
    except requests.RequestException as exc:
        print(f"Ошибка сети при запросе слова: {exc}")
        return None


def word_game() -> None:
    print("Добро пожаловать в игру!")
    while True:
        word_dict = get_english_words()
        if not word_dict:
            print("Не удалось получить слово. Попробуйте позже.")
            break

        word_en = word_dict["word_en"].lower()
        word_ru = word_dict["word_ru"].lower()
        definition_ru = word_dict["definition_ru"]

        print(f"\nЗначение слова — {definition_ru}")
        user = input("Что это за слово? (можно на русском или английском): ").strip().lower()

        if user in {word_ru, word_en}:
            print(f"Всё верно! ({word_en} — {word_ru})")
        else:
            print(f"Ответ неверный. Было загадано: {word_ru} (англ.: {word_en})")

        play_again = input("Хотите сыграть ещё раз? да/нет: ").strip().lower()
        if play_again != "да":
            print("Спасибо за игру!")
            break


if __name__ == "__main__":
    word_game()