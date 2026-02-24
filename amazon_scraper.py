from bs4 import BeautifulSoup
import requests
import pandas as pd
import time

# Amazon product URL
url = "https://www.amazon.com/dp/B0CL5KNB9M"

# Better headers to reduce blocking
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

# Send request
response = requests.get(url, headers=HEADERS)

print("Status Code:", response.status_code)

# If blocked, stop
if response.status_code != 200:
    print("Request blocked by Amazon.")
    exit()

# Parse HTML
soup = BeautifulSoup(response.content, "html.parser")

# Extract product title
title = soup.find("span", id="productTitle")
title = title.get_text(strip=True) if title else "N/A"

# Extract price
price = soup.find("span", class_="a-offscreen")
price = price.get_text(strip=True) if price else "N/A"

# Extract rating
rating = soup.find("span", class_="a-icon-alt")
rating = rating.get_text(strip=True) if rating else "N/A"

# Extract review count
review_count = soup.find("span", id="acrCustomerReviewText")
review_count = review_count.get_text(strip=True) if review_count else "N/A"

# Print results
print("Title:", title)
print("Price:", price)
print("Rating:", rating)
print("Review Count:", review_count)

# Save to DataFrame
df = pd.DataFrame([{
    "Title": title,
    "Price": price,
    "Rating": rating,
    "Review Count": review_count,
    "URL": url
}])

# Save files
df.to_csv("amazon_product.csv", index=False)
df.to_excel("amazon_product.xlsx", index=False)

print("Files saved successfully!")