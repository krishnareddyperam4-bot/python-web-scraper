import csv
import requests
from bs4 import BeautifulSoup

URL = "http://toscrape.com"

print("Connecting to the website...")
response = requests.get(URL)

if response.status_code == 200:
    print("Success! Extracting data...")
    soup = BeautifulSoup(response.text, "html.parser")
    quote_elements = soup.find_all("div", class_="quote")

    with open("scraped_quotes.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Quote", "Author", "Tags"])

        for element in quote_elements:
            text = element.find("span", class_="text").text
            author = element.find("small", class_="author").text
            tags = [tag.text for tag in element.find_all("a", class_="tag")]
            writer.writerow([text, author, ", ".join(tags)])

    print("Done! Data successfully saved to 'scraped_quotes.csv'.")
else:
    print(f"Failed to fetch data. Error code: {response.status_code}")