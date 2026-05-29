# Simple web scraper for quotes.toscrape.com
# Saves quotes into a CSV file

import csv

import requests
from bs4 import BeautifulSoup


URL = "https://quotes.toscrape.com/"
OUTPUT_FILE = "quotes.csv"


def get_page_html(url):
    """Download webpage HTML"""

    response = requests.get(url)

    # Stop program if request fails
    response.raise_for_status()

    return response.text


def extract_quotes(html):
    """Extract quotes, authors, and tags"""

    soup = BeautifulSoup(html, "html.parser")

    quotes_data = []

    # Find all quote blocks
    quote_blocks = soup.find_all("div", class_="quote")

    # Add numbering using enumerate()
    for number, quote in enumerate(quote_blocks, start=1):

        # Quote text
        text = quote.find("span", class_="text").get_text(strip=True)

        # Author name
        author = quote.find("small", class_="author").get_text(strip=True)

        # Tags
        tag_elements = quote.find_all("a", class_="tag")

        tags = []

        for tag in tag_elements:
            tags.append(tag.get_text(strip=True))

        quotes_data.append({
            "number": number,
            "text": text,
            "author": author,
            "tags": ", ".join(tags)
        })

    return quotes_data


def save_to_csv(data, filename):
    """Save data into CSV"""

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        # CSV header
        writer.writerow(["No.", "Quote", "Author", "Tags"])

        # CSV rows
        for item in data:

            writer.writerow([
                item["number"],
                item["text"],
                item["author"],
                item["tags"]
            ])

            # Add empty row for spacing
            writer.writerow([])


def main():

    try:
        print("Downloading webpage...")

        html = get_page_html(URL)

        print("Extracting quotes...")

        quotes = extract_quotes(html)

        print(f"Found {len(quotes)} quotes")

        save_to_csv(quotes, OUTPUT_FILE)

        print(f"Data saved to '{OUTPUT_FILE}'")

    except requests.exceptions.RequestException as error:
        print("Request failed:")
        print(error)

    except Exception as error:
        print("Something went wrong:")
        print(error)


if __name__ == "__main__":
    main()