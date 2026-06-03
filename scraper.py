import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/catalogue/page-1.html"

def scrape_products():
    products = []
    page = 1

    print("Scraping products...")

    while True:
        url = f"https://books.toscrape.com/catalogue/page-{page}.html"
        response = requests.get(url)

        if response.status_code != 200:
            break  # no more pages

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        if not books:
            break

        for book in books:
            name   = book.h3.a["title"]
            price  = book.find("p", class_="price_color").text.strip()
            rating = book.p["class"][1]  # e.g. "Three"

            products.append({
                "Name": name,
                "Price": price,
                "Rating": rating
            })

        print(f"  Page {page} done ({len(books)} products)")
        page += 1

    return products


def save_to_csv(products, filename="products.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Name", "Price", "Rating"])
        writer.writeheader()
        writer.writerows(products)
    print(f"\nSaved {len(products)} products to '{filename}'")


if __name__ == "__main__":
    products = scrape_products()
    save_to_csv(products)

    # Preview first 5
    print("\nPreview:")
    print(f"{'Name':<50} {'Price':<10} {'Rating'}")
    print("-" * 70)
    for p in products[:5]:
        print(f"{p['Name'][:48]:<50} {p['Price']:<10} {p['Rating']}")