import sys
import requests
from bs4 import BeautifulSoup

def scrape_wikipedia_article(url):
    """
    Scrapes a Wikipedia article, extracts the title and the main content,
    and prints them to the console.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an exception for bad status codes

        soup = BeautifulSoup(response.content, 'html.parser')

        # Find the title
        title = soup.find(id="firstHeading")
        if title:
            print(f"Title: {title.text}\n")
        else:
            print("Title not found.")
            return

        # Find the main content
        content_div = soup.find(id="mw-content-text")
        if not content_div:
            print("Content not found.")
            return

        # Extract and print all the paragraphs
        print("Content:")
        paragraphs = content_div.find_all('p')
        for p in paragraphs:
            print(p.get_text())
            print() # Add a blank line for readability

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python ai_learner.py <wikipedia_url>")
        sys.exit(1)

    article_url = sys.argv[1]
    scrape_wikipedia_article(article_url)
