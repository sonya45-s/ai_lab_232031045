
import re
from typing import Dict, Set, Tuple
from bs4 import BeautifulSoup
import requests
import sys


# REGEX PATTERNS (Customizable)

EMAIL_PATTERN = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
PHONE_PATTERN = r'(\+?\d{1,3}[-.\s]?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4})'


# Extract function

def extract_from_text(text: str) -> Tuple[Set[str], Set[str]]:
    """Extract emails & phones from raw text using regex."""
    emails = set(re.findall(EMAIL_PATTERN, text, re.IGNORECASE))
    phones = set(re.findall(PHONE_PATTERN, text))
    return emails, phones


def extract_from_html(html_content: str) -> Dict[str, Set[str]]:
    """Parse HTML and extract contacts from all text."""
    soup = BeautifulSoup(html_content, 'html.parser')
    text = soup.get_text(separator=' ', strip=True)  # Flatten to text
    emails, phones = extract_from_text(text)
    return {'emails': emails, 'phones': phones}


def fetch_html_from_url(url: str) -> str:
    """Fetch HTML content from URL."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Error fetching {url}: {e}")
        return ""


def fetch_html_from_file(filepath: str) -> str:
    """Read HTML from local file."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return f.read()
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
        return ""



# Main extractor

def extract_contacts(source: str, is_url: bool = True) -> Dict[str, Set[str]]:
    """Main function: Extract from URL or file path."""
    if is_url:
        html = fetch_html_from_url(source)
    else:
        html = fetch_html_from_file(source)
    
    if not html:
        return {'emails': set(), 'phones': set()}
    
    return extract_from_html(html)



# Sample HTML (Embedded for Demo)

SAMPLE_HTML = """
<!DOCTYPE html>
<html>
<head><title>Sample Contact Page</title></head>
<body>
    <h1>Contact Us</h1>
    <p>Email us at: jim@example.com or support@company.org</p>
    <p>Phone: +1 (415) 555-0132 or 12523-4566-8954-8956</p>
    <address>
        <a href="mailto:jim@example.com">jim@example.com</a><br />
        <a href="tel:+14155550132">+1 (415) 555-0132</a>
    </address>
    <form>
        <label for="email">Email: </label>
        <input type="email" id="email" name="email" placeholder="your@email.com">
        <label for="phone">Phone: </label>
        <input type="tel" id="phone" name="phone" placeholder="(123) 456-7890">
    </form>
    <p>Reach out via info@test.com or call 555-1234.</p>
</body>
</html>
"""


# Demo / Main

if __name__ == "__main__":
    print("=== Extract Contact Information from HTML (Extra Credit) ===\n")

    print("1. Testing with Embedded Sample HTML:")
    contacts = extract_from_html(SAMPLE_HTML)
    print(f"   Emails: {contacts['emails']}")
    print(f"   Phones: {contacts['phones']}\n")


    print("Extraction complete! Customize PATTERNS for better accuracy.")