import time

import requests

import parsel

import re

from tech_news.database import create_news
from tech_news.scraper import (
    fetch,
    scrape_updates,
    scrape_next_page_link,
    scrape_news,
)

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
def scrape_news(html_content: str) -> dict:
    sel = parsel.Selector(text=html_content)
    first_paragraphy = ''.join(sel.css(
        "div.entry-content > p:first-of-type *::text"
    ).getall()).strip()

    return {
        "url": sel.css('link[rel="canonical"]::attr(href)').get(),
        "title": sel.css("h1.entry-title::text").get().strip(),
        "timestamp": sel.css("li.meta-date::text").get(),
        "writer": sel.css("span.fn a::text").get().strip(),
        "reading_time": int(re.search(r"\d+", sel.css(
            "li.meta-reading-time::text"
        ).get() or "0").group()),
        "summary": first_paragraphy,
        "category": sel.css("span.label::text").get()
    }


# Requisito 5
def get_tech_news(n: int):
    news_collected = []
    url = "https://blog.betrybe.com/"

    while len(news_collected) < n:
        html_content = fetch(url)
        updates = scrape_updates(html_content)

        for update_url in updates:
            if len(news_collected) >= n:
                break
            news_html = fetch(update_url)
            news_data = scrape_news(news_html)
            news_collected.append(news_data)

        # Avança para a próxima página
        url = scrape_next_page_link(html_content)
        if not url:  
            break

    # Insere as notícias coletadas no banco de dados
    create_news(news_collected)

    # Retorna as notícias coletadas
    return news_collected
