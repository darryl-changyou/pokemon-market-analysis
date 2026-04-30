import requests
from bs4 import BeautifulSoup

base_url = 'https://www.pricecharting.com/console/pokemon-prismatic-evolutions?sort=model-number&model-number=&exclude-hardware=false&exclude-variants=false&show-images=true&in-collection='
response = requests.get(base_url)
soup = BeautifulSoup(response.content, 'html.parser')

table = soup.find('table', class_='js-addable hoverable-rows')
tbody = table.find('tbody')
rows = tbody.find_all('tr')
for row in rows:
    item_id = row.get('data-product')
    item_name = row.find('td', class_='title').find('a').text.strip()
    ungraded_price = row.find('td', class_='price numeric used_price').text.strip()
    grade9_price = row.find('td', class_='price numeric cib_price').text.strip()
    grade10_price = row.find('td', class_='price numeric new_price').text.strip()

    print(f"{item_id} | {item_name} | Ungraded: {ungraded_price} | Grade 9: {grade9_price} | Grade 10: {grade10_price}")

url_2 = 'https://www.pricecharting.com/console/pokemon-prismatic-evolutions?sort=model-number&when=none&release-date=2025-07-31&exclude-variants=false&exclude-hardware=false&cursor=50&format=json'

response2 = requests.get(url_2)
items = response2.json()
products = items['products']
for product in products:
    print(f"{product['id']} | {product['productName']} | Ungraded: {product['price1']} | Grade 9: {product['price2']} | Grade 10: {product['price3']}")