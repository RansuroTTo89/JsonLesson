import requests
import bs4
import json

URL = 'https://upl.uz/'

response = requests.get(URL)
response.raise_for_status()

site_html = response.text

print(site_html)


soup = bs4.BeautifulSoup(site_html, 'html.parser')

content = soup.find('div', id='upl-content')

print(content)

items = content.find_all('div', {'class': 'sh-news'})

print(len(items))

for item in items:
    title = item.find('h2', class_='sh-title').get_text
    print(title)
    href = item.find('a')['href']

    img_tag = item.find('img')['src']
    side_date = item.find('div', class_='side-date').find('span').get_text()
    text = item.find('div', class_='sh-text').next.get_text()

    inner_page = requests.get(href)
    inner_page.raise_for_status()
    inner_soup = bs4.BeautifulSoup(inner_page.text, 'html.parser')

    inner_data = []

    result.append({
        'title': title,
        'img': img,
        'href': href,
        'date': side_date,
        'text': text
    })





with open(file_path, 'r', encoding='utf-8') as f:
    loaded_data = json.load(f)

discussed_block = inner_soup.find('div', class_='right-p')

if discussed_block:
    links = discussed_block.find_all('a')

    for link in links:
        d_title = link.get_text(strip=True)
        d_href = link.get('href')

        if d_title:
            inner_data.append({
                'discussed_title': d_title,
                'discussed_href': d_href
            })