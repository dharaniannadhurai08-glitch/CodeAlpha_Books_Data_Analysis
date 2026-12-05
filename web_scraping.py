
import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/"
next_page = "https://books.toscrape.com/catalogue/page-1.html"

books = []

while next_page:

    response = requests.get(next_page)

    if response.status_code != 200:
        print("Page loading failed!")
        break

    soup = BeautifulSoup(response.text, "html.parser")

    book_items = soup.find_all("article", class_="product_pod")

    for book in book_items:

        name = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.strip()
        rating = book.find("p", class_="star-rating")["class"][1]
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        books.append({
            "Book Name": name,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

    next_link = soup.select_one("li.next a")

    if next_link:
        next_page = base_url + next_link["href"]
    else:
        next_page = None

df = pd.DataFrame(books)

df.to_csv("books_dataset.csv", index=False, encoding="utf-8-sig")

print("All pages scraped successfully!")
print("Total books collected:", len(df))
print(df.head())
