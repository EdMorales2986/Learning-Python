import bs4
import requests
import lxml

url = "http://books.toscrape.com/"
result = requests.get(url)
soup = bs4.BeautifulSoup(result.text, "lxml")

url_paginated = "https://books.toscrape.com/catalogue/page-{page}.html"

# Get all book titles and image URLs
# thumbnails = soup.select(".thumbnail")[0]
# for thumbnail in thumbnails:
#     title = thumbnail['alt']
#     img_url = thumbnail["src"]
#     print(f"Title: {title}, Image URL: {url}{img_url}")

# Download the 13th book's image
# thumbnail = soup.select(".thumbnail")[13]
# img_url = url + thumbnail["src"]
# img_req = requests.get(img_url)
# file = open("book.jpg", "wb")
# file.write(img_req.content)
# file.close()

# Get all book titles and image URLs from all pages
# for page in range(1, 51):
#     result = requests.get(url_paginated.format(page=page))
#     soup = bs4.BeautifulSoup(result.text, "lxml")
#     thumbnails = soup.select(".thumbnail")
#     for thumbnail in thumbnails:
#         title = thumbnail["alt"]
#         img_url = url + thumbnail["src"]
#         print(f"Title: {title}, Image URL: {img_url}")

# Get all book titles and image URLs from five star books
five_star_books = []
for page in range(1, 51):
    result = requests.get(url_paginated.format(page=page))
    soup = bs4.BeautifulSoup(result.text, "lxml")
    item = soup.select(".product_pod")
    for book in item:
        if len(book.select(".star-rating.Five")) != 0:
            title = book.select("img")[0]["alt"]
            img_url = url + book.select("img")[0]["src"]
            # print(f"Title: {title}, Image URL: {img_url}")
            five_star_books.append((title, img_url))
    
# print(five_star_books)
for book in five_star_books:
    # print(f"Title: {book[0]}, Image URL: {book[1]}")
    # write a file containing all results
    text_file = open("five_star_books.txt", "a", encoding="utf-8")
    text_file.write(f"Title: {book[0]}, Image URL: {book[1]}\n")
    text_file.close()

