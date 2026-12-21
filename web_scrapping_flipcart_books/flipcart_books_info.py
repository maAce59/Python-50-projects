"""
What a "parsed document tree" actually means
response.text is just a flat string—millions of characters with <div class="...">, <a href="...">, and text jammed together. To a computer, that string has no awareness of nesting, attributes, or relationships yet.

Parsing reads that string and turns it into an in-memory tree of Python objects (a DOM-like structure):

    - Each HTML tag becomes a node (div, a, span, etc.).
    - Attributes (class, href, id) live on those nodes as dictionaries.
    - Nested tags become children of their enclosing tag, and text becomes child content.

Think of the difference between:

    - Raw HTML string: "<div class='book'><a href='/b1'>Title</a><span>$10</span></div>"
    - Parsed tree: div → contains a (with href="/b1" and text "Title") and span (with text "$10").

Why you need it instead of plain strings/regex
    * Nested queries: You can ask "find all a tags inside a book card" instead of guessing how far apart characters are.
    * Broken HTML recovery: Real websites (especially big storefronts) ship messy, unclosed, or malformed tags. A parser repairs/balances the tree rather than choking.
    * Attributes & text separation: Grabbing tag["href"] or tag.get_text(strip=True) is clean and resilient to whitespace or formatting changes.
    * Selectors: Enables CSS selectors (.select(...)) and traversal (.parent, .find_next_sibling()).

What difference "html.parser" makes
"html.parser" is the parser backend Beautiful Soup uses to build that tree. It's Python's built-in standard-library HTML parser—so zero extra installs, decent speed, and reasonably lenient error handling.

"html.parser" : No extra dependencies; good baseline : Slower on huge pages; can be slightly less forgiving on very broken HTML than lxml/html5lib
"lxml" : Very fast; great for HTML & XML : Requires installing lxml (C dependency) 

Once you have soup, you treat it like a searchable, navigable tree of HTML elements. Most of the methods you use on soup also work on any Tag object you pull out of it (like a single book card).

    1. Searching (the ones you'll use 90% of the time)
        soup.find(name, attrs, string, ...) — Returns the first matching tag (or None).
            example: first_link = soup.find("a")

        soup.find_all(name, attrs, limit, ...) — Returns a ResultSet (behaves like a Python list) of all matching tags.
            example: cards = soup.find_all("div", class_="sl-SOI")  # example class name
        
        soup.select(css_selector) — Uses CSS selectors; returns a list of matching tags.
            example: titles = soup.select("div.book-card a.title")
    
    2. Reading data from a tag
        .get_text(strip=True) (or .text) — Extracts visible text inside a tag and its descendants.
            title = link.get_text(strip=True)

        Tag attributes (tag["href"], tag.get("href")) — Reads HTML attributes. Prefer .get() so missing attributes don't raise KeyError.
            url = link.get("href")


given: <div class="card book-card" data-id="ITM123" data-index="0"></div>
div.attrs gives you:
            {
                "class": ["card", "book-card"],    #multi-valued attributes become lists. while single-value attributes become strings
                "data-id": "ITM123",
                "data-index": "0",
            }

Safe lookups: Use div.attrs.get("data-id") or div.get("data-id") instead of div.attrs["data-id"] so missing attributes don't raise KeyError.


"""
import requests
from bs4 import BeautifulSoup
import os
import csv

URL = 'https://www.flipkart.com/books/~cs-zekg9kh5n3/pr?sid=bks&collection-tab-name=Fiction+-+NL&ctx=eyJjYXJkQ29udGV4dCI6eyJhdHRyaWJ1dGVzIjp7InRpdGxlIjp7Im11bHRpVmFsdWVkQXR0cmlidXRlIjp7ImtleSI6InRpdGxlIiwiaW5mZXJlbmNlVHlwZSI6IlRJVExFIiwidmFsdWVzIjpbIkZpY3Rpb24iXSwidmFsdWVUeXBlIjoiTVVMVElfVkFMVUVEIn19fX19&page=1'

FILENAME = 'booksinfo.csv'


response = requests.get(URL)

soup = BeautifulSoup(response.text, "html.parser")   # returns a BeautifulSoup object(a parsed document)

books = soup.find_all("div", attrs={"data-id": True})

book_list = []

for book in books:
    child = book.find("div", class_="RGLWAk")
    if child:
        book_name = child.find("a", class_ = "pIpigb").get_text(strip = True)
        book_attributes = child.find("div", class_ = "U_GKRr" ).get_text(strip = True)
        book_price = child.find("div", class_ = "hZ3P6w").get_text(strip=True)
        book_list.append({"Books Title": book_name, "Attributes": book_attributes, "Price": book_price})


def save_book_list(listofdict):
    with open(FILENAME, 'w', encoding='utf-8', newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["Books Title","Attributes","Price"])
        writer.writeheader()
        writer.writerows(listofdict)

save_book_list(book_list)
print(f"Saved {len(book_list)} books to {FILENAME}")


