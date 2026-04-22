import requests
url = 'https://books.toscrape.com/catalogue/category/books/historical-fiction_4/index.html'
r = requests.get(url)
print(r.status_code)
with open('index.html', 'w') as f:
    f.write(r.text) 
    import requests
from bs4 import BeautifulSoup

url = 'https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html'

r = requests.get(url)
soup = BeautifulSoup(r.text, 'html.parser')

# Extract title
title = soup.find('h1').text

# Extract price
price = soup.find('p', class_='price_color').text

# Extract stock
stock = soup.find('p', class_='instock availability').text.strip()

# Extract description
desc = soup.find('meta', attrs={'name': 'description'})['content'].strip()

print("Title:", title)
print("Price:", price)
print("Stock:", stock)
print("Description:", desc)

import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://books.toscrape.com/catalogue/page-1.html"
r = requests.get(url)
soup = BeautifulSoup(r.text, "html.parser")

books = soup.find_all("article", class_="product_pod")

data = []

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    stock = book.find("p", class_="instock availability").text.strip()

    data.append({
        "title": title,
        "price": price,
        "stock": stock
    })

df = pd.DataFrame(data)
print(df)
df.to_csv("books_page1.csv", index=False)

all_data = []

for page in range(1, 51):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        stock = book.find("p", class_="instock availability").text.strip()

        all_data.append({
            "title": title,
            "price": price,
            "stock": stock
        })

df = pd.DataFrame(all_data)
df.to_csv("all_books.csv", index=False)

print("Saved", len(df), "books")

# cleaning the data 

import pandas as pd

df = pd.read_csv("all_books.csv")


df["price"] = df["price"].str.replace("£", "", regex=False).astype(float)
df["stock"] = df["stock"].str.strip()
df = df.drop_duplicates()
df = df.fillna("Unknown")
df.to_csv("cleaned_books.csv", index=False)

print(df.head())
df = pd.read_csv("all_books.csv")
df["price"] = df["price"].str.replace(r"[^0-9.]", "", regex=True).astype(float)

print(df.head())
print("Total Books:", len(df))
print("Average Price:", df["price"].mean())
print("Cheapest Book:")
print(df.loc[df["price"].idxmin()])
print("Most Expensive Book:")
print(df.loc[df["price"].idxmax()])
import sqlite3

conn = sqlite3.connect("books.db")
df.to_sql("books", conn, if_exists="replace", index=False)
conn.close()
