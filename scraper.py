import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

# Create output folder
os.makedirs("output", exist_ok=True)

base_url = "https://books.toscrape.com/catalogue/page-{}.html"
all_books = []

for page in range(1, 51):
    url = base_url.format(page)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "lxml")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        all_books.append({
            "Title": book.h3.a["title"],
            "Price": book.find("p", class_="price_color").text,
            "Availability": book.find("p", class_="instock").text.strip(),
            "Rating": book.find("p", class_="star-rating")["class"][1]
        })

df = pd.DataFrame(all_books)

print(df.head())
print("Total rows:", len(df))

# Save Excel correctly
df.to_excel("output/books.xlsx", index=False)

print("✅ Data saved successfully in output/books.xlsx")
