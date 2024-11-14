# Requisito 1

import time

import requests

import parsel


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
def scrape_news(html_content):
    """Seu código deve vir aqui"""
    raise NotImplementedError


# Requisito 5
def get_tech_news(amount):
    """Seu código deve vir aqui"""
    raise NotImplementedError
