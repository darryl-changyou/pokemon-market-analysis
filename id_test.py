import requests
from bs4 import BeautifulSoup

idx = 0

#products under html
base_url = 'https://www.pricecharting.com/console/pokemon-prismatic-evolutions?sort=model-number&model-number=&exclude-hardware=false&exclude-variants=false&show-images=true&in-collection='
response = requests.get(base_url)
soup = BeautifulSoup(response.content, 'html.parser')

table = soup.find('table', class_='js-addable hoverable-rows')
tbody = table.find('tbody')
rows = tbody.find_all('tr')

for row in rows:
    #item_id = row.get('data-product')
    item_name = row.find('td', class_='title').find('a').text.strip()
    ungraded_price = row.find('td', class_='price numeric used_price').text.strip()
    grade9_price = row.find('td', class_='price numeric cib_price').text.strip()
    grade10_price = row.find('td', class_='price numeric new_price').text.strip()
    idx += 1

    print(f"{idx} | {item_name} | Ungraded: {ungraded_price} | Grade 9: {grade9_price} | Grade 10: {grade10_price}")

#function to find empty dict values

def safe_get(value):
    return value if value not in [None, '', 'null'] else 'N/A'

#additional fetch request
base2_url = 'https://www.pricecharting.com/console/pokemon-prismatic-evolutions?sort=model-number&when=none&release-date=2025-07-31&exclude-variants=false&exclude-hardware=false&cursor='
for i in range(50, 451, 50):
    url_extra = '&format=json'
    url_addon = str(i) + url_extra
    url_2 = base2_url + url_addon

    response2 = requests.get(url_2)
    items = response2.json()
    products = items['products']
    for product in products:
        ungraded_price_2 = safe_get(product.get('price1', 'N/A'))
        grade9_price_2 = safe_get(product.get('price2', 'N/A'))
        grade10_price_2 = safe_get(product.get('price3', 'N/A'))
        idx +=1

        print(f"{idx} | {product['productName']} | Ungraded: {ungraded_price_2} | Grade 9: {grade9_price_2} | Grade 10: {grade10_price_2}")
