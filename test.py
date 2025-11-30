from bs4 import BeautifulSoup
import requests
import pandas as pd


page = requests.get("https://portail.tawssil.ma/web#action=441&model=cp.coli&view_type=kanban&cids=1&menu_id=264")
page_content = page.content
soup = BeautifulSoup(page_content , 'lxml')
print(soup)