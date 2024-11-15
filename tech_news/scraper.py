import time

import requests

import parsel

from bs4 import BeautifulSoup

import re


# Requisito 1
def fetch(url):
    # Definindo o cabeçalho com o User-Agent requerido
    headers = {"user-agent": "Fake user-agent"}

    # Rate limit: aguardar 1 segundo entre cada requisição
    time.sleep(1)

    try:
        # Realiza a requisição com timeout de 3 segundos
        response = requests.get(url, headers=headers, timeout=3)

        # Verifica se o status code é 200
        if response.status_code == 200:
            return response.text  # Retorna o conteúdo HTML
        else:
            return None  # Retorna None para status diferente de 200
    except requests.exceptions.Timeout:
        # Retorna None em caso de timeout
        return None


# Requisito 2
def scrape_updates(html_content):
    # Fazendo o parsing do conteúdo HTML com Parsel
    page = parsel.Selector(html_content)
    # Buscando todos os links de notícias nos cards, ignorando o dest.
    links = page.css(
        "a.cs-overlay-link::attr(href)"
    ).getall()
    return links if links else []


# Requisito 3
def scrape_next_page_link(html_content):
    # Cria um seletor Parsel a partir do conteúdo HTML
    selector = parsel.Selector(html_content)
    # Extrai o link da próxima página usando o seletor CSS correto
    next_page_link = selector.css("a.next.page-numbers::attr(href)").get()
    # Retorna o link encontrado ou None, se não houver link
    return next_page_link


# Requisito 4
def scrape_news(html: str) -> dict:
    # Cria o objeto BeautifulSoup a partir do conteúdo HTML
    soup = BeautifulSoup(html, 'html.parser')
    # Extrair URL
    url = soup.find('link', rel='canonical')['href']
    # Extrair título
    title = soup.find('h1', class_='hero-title').get_text().strip()
    # Extrair data (timestamp)
    timestamp = soup.find('li', class_='meta-date').get_text().strip()
    # Extrair autor (writer)
    writer = soup.find('a', class_='url fn n').get_text().strip()
    # Extrair tempo de leitura (reading_time) usando regex
    reading_time_text = soup.find(
        'li', class_='meta-reading-time'
    ).get_text().strip()
    reading_time = int(re.search(
        r'\d+', reading_time_text
    ).group()) if reading_time_text else 0
    # Extrair sumário (summary) com base no primeiro parágrafo
    summary = ''.join(soup.select(
        'div.entry-content > p:first-of-type *::text'
    )).strip()
    # Extrair categoria (category)
    category = soup.find('span', class_='label').get_text().strip()
    # Retorna o dicionário com os dados extraídos
    return {
        "url": url,
        "title": title,
        "timestamp": timestamp,
        "writer": writer,
        "reading_time": reading_time,
        "summary": summary,
        "category": category,
    }


# Requisito 5
def get_tech_news(amount):
    """Seu código deve vir aqui"""
    raise NotImplementedError
