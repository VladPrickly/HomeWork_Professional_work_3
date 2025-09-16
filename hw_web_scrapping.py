import requests
import bs4

keywords = ['дизайн', 'фото', 'web', 'python']

response = requests.get('https://habr.com/ru/articles/')
soup = bs4.BeautifulSoup(response.text, 'lxml')
articles_div = soup.select_one('div.tm-articles-list')
articles_list = articles_div.select('div.tm-article-snippet')

flag = True
for article in articles_list:
    link = f'https://habr.com{article.select_one('a.tm-title__link')['href']}'
    title = article.select_one('a.tm-title__link').text
    date = (article.time['title']).split(', ')[0]
    time = (article.time['title']).split(', ')[1]
    for word in keywords:
        if word in title:
            print(f'Статья, удовлетворяющая требованиям, называется "{title}", размещена на странице {link}, опубликована {date}, в {time}.')
            flag = False
            break
if flag:
    print(f'Статей, удовлетворяющих требованиям, не найдено.')
