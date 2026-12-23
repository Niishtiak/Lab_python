import json
from collections import Counter
from urllib.parse import urljoin
import requests
from bs4 import BeautifulSoup

URL = "https://ticketpro.by/"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}


def main():
    response = requests.get(URL, headers=HEADERS, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    items = []
    for card in soup.select(".group\\/card"):
        parts = [p.strip() for p in card.get_text(" | ", strip=True).split("|") if p.strip()]
        if len(parts) < 3:
            continue

        category = parts[0].replace("•", "").strip()
        date = parts[1].strip()
        title = " ".join(parts[2:]).strip()

        link_el = card if card.name == "a" else card.find("a")
        link = urljoin(URL, link_el["href"]) if link_el and link_el.get("href") else URL

        items.append({
            "category": category,
            "date": date,
            "title": title,
            "url": link,
        })

    if not items:
        print("Карточки .group/card не найдены.")
        return

    categories_count = Counter(item["category"] for item in items)
    dates_count = Counter(item["date"] for item in items)
    most_active_date, most_active_count = dates_count.most_common(1)[0]

    result = {
        "source_url": URL,
        "total_items": len(items),
        "stats": {
            "by_category": dict(categories_count),
            "most_active_date": f"{most_active_date} ({most_active_count} публикаций)",
            "unique_dates": len(dates_count),
        },
        "items": items,
    }

    with open("afisha_result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"Собрано записей с {URL}: {len(items)}")
    print("По категориям:", dict(categories_count))
    print(f"Самая активная дата: {most_active_date} ({most_active_count} публикаций)")
    print(f"Уникальных дат: {len(dates_count)}")
    print("Результат сохранён в afisha_result.json")


if __name__ == "__main__":
    main()