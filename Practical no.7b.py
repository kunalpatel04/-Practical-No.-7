import requests
from bs4 import BeautifulSoup

print("Name: Kunal")
print("Roll No: S-101")

url = "https://en.wikipedia.org/wiki/Lionel_Messi"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)
print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

print("\nFirst 3 Paragraphs:")
paragraphs = soup.find_all("p")

for i, p in enumerate(paragraphs[:3], 1):
    print(i, p.get_text(" ", strip=True))

print("\nImage URLs:")
images = soup.find_all("img")

for img in images:
    src = img.get("src")
    if src:
        print(src)

links = soup.find_all("a")
print("\nTotal number of links:", len(links))

print("\nHeadings:")
headings = soup.find_all(["h1", "h2", "h3"])

for heading in headings:
    text = heading.get_text(" ", strip=True)
    if text:
        print(text)

print("\nLanguages:")
languages = soup.select("li.interlanguage-link a")

for language in languages:
    print(language.get_text(" ", strip=True))
