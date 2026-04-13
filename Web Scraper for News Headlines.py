import requests
from bs4 import BeautifulSoup

# Website URL (example: BBC News)
url = "https://www.bbc.com/news"

# Send request
response = requests.get(url)

# Parse HTML
soup = BeautifulSoup(response.text, "html.parser")

# Find headlines (BBC uses 'h3')
headlines = soup.find_all("h3")

print("📰 Latest News Headlines:\n")

for i, headline in enumerate(headlines[:10]):  # Top 10
    print(f"{i+1}. {headline.text.strip()}")
    