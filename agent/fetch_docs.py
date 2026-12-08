
import requests
from bs4 import BeautifulSoup

# Official HubSpot developer documentation
URL = "https://developers.hubspot.com/developer-platform-basics"

try:
    response = requests.get(
        URL,
        headers={"User-Agent": "Mozilla/5.0"},
        timeout=20
    )

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    # Remove unnecessary page elements
    for element in soup(["script", "style", "nav", "footer"]):
        element.decompose()

    title = soup.title.get_text(strip=True) if soup.title else "No title found"
    page_text = soup.get_text(separator=" ", strip=True)

    print("Documentation fetched successfully!")
    print("\nPage title:", title)
    print("\nExtracted documentation (first 2000 characters):")
    print(page_text[:2000])

    output_file = "research/hubspot_docs.txt"

    with open(output_file, "w", encoding="utf-8") as file:
        file.write(page_text)

    print(f"\nDocumentation saved to: {output_file}")

except requests.RequestException as error:
    print("Could not fetch documentation.")
    print("Error:", error)
    
