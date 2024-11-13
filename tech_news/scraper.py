# Requisito 1

import html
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
    # Buscando todos os links de notícias nos cards, ignorando o destaque
    links = page.css(
        'a[href^="https://blog.betrybe.com"]::attr(href)'
    ).getall()
    # Se não encontrar nenhum link, retorna lista vazia
    if not links:
        return []
    # Exclui o link da notícia em destaque (primeiro item da lista)
    return links[1:]


# Requisito 3
def scrape_next_page_link(html_content):
    """Seu código deve vir aqui"""
    raise NotImplementedError


# Requisito 4
def scrape_news(html_content):
    """Seu código deve vir aqui"""
    raise NotImplementedError


# Requisito 5
def get_tech_news(amount):
    """Seu código deve vir aqui"""
    raise NotImplementedError
