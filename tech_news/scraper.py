import time

import requests

import parsel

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
    # Inicializa o selector com o conteúdo HTML
    selector = parsel.Selector(text=html)
    # Extrai a URL (link canônico)
    url = selector.css('link[rel="canonical"]::attr(href)').get() or ""
    # Extrai o título (title) e remove espaços extras
    title = selector.css(
        "h1.hero-title::text"
    ).get().strip() if selector.css("h1.hero-title::text") else ""
    # Extrai a data (timestamp) e ajusta para o formato correto
    timestamp = selector.css(
      "li.meta-date::text"
     ).get().strip() if selector.css("li.meta-date::text") else ""
    if timestamp:
        timestamp = re.sub(
        r"(\d{2})/(\d{2})/(\d{4})", r"\1/\2/\3", timestamp
    )
    # Extrai o nome do autor (writer)
    writer = selector.css(
        "a.url.fn.n::text"
    ).get().strip() if selector.css("a.url.fn.n::text") else ""
    # Extrai o tempo de leitura e converte para inteiro
    reading_time = selector.css("li.meta-reading-time::text").get()
    if reading_time:
        reading_time = int(re.search(
        r'\d+', reading_time.strip()
    ).group())  # Pega apenas o número
    else:
        reading_time = 0
    # Extrai o sumário (summary) do primeiro parágrafo
    summary = ''.join(selector.css(
        "div.entry-content > p:first-of-type *::text"
    ).getall()).strip() or ""
    # Extrai a categoria (category)
    category = selector.css(
        "span.label::text"
    ).get().strip() if selector.css("span.label::text") else ""
    # Retorna o dicionário com todos os dados
    return {
        "url": url,
        "title": title,
        "timestamp": timestamp,
        "writer": writer,
        "reading_time": reading_time,
        "summary": summary,
        "category": category
    }


# Requisito 5
def get_tech_news(amount):
    """Seu código deve vir aqui"""
    raise NotImplementedError
