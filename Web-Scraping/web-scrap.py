import requests
from bs4 import BeautifulSoup
import pandas as pd
from collections import Counter

# Target website — you can change this to any public news site
# url = 'https://www.bbc.com/news'
url = 'http://books.toscrape.com/'

response = requests.get(url, verify=False)
soup = BeautifulSoup(response.text,'html.parser')


# Find headline elements (adjust the selector based on the site)
headlines = soup.find_all('h3')

# Extract and clean text

data = []
for tag in headlines:
    text = tag.get_text().strip()
    if text:
        data.append(text)

print("data :", data)

# Convert to DataFrame 

df = pd.DataFrame(data, columns=['Headline'])
print(df.head())

# Save to CSV
df.to_csv('books_headlines.csv', index=False)

# Show most common words in headlines

# word_list = ' '.join(df['Headline']).lower().split()
# common_words = Counter(word_list)
# print(common_words.most_common(10))