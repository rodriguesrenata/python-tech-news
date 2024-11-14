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
    selector = parsel.Selector(html_content)
    
    # Extraindo cada um dos campos solicitados
    url = selector.css("meta[property='og:url']::attr(content)").get()  # URL da notícia
    
    title = selector.css("h1.post-title::text").get().strip()  # Título da notícia
    
    timestamp = selector.css("time.entry-date::attr(datetime)").get()  # Data no formato ISO, vamos converter para dd/mm/AAAA
    
    writer = selector.css("span.author a::text").get()  # Nome do autor
    
    reading_time_text = selector.css("span.reading-time::text").get()
    reading_time = int(reading_time_text.split()[0]) if reading_time_text else 0  # Tempo de leitura em minutos
    
    summary = selector.css("div.entry-content p::text").get().strip()  # Primeiro parágrafo como resumo
    
    category = selector.css("a.category-style span::text").get()  # Categoria da notícia

    # Convertendo a data para o formato dd/mm/AAAA
    if timestamp:
        timestamp = timestamp[:10].replace("-", "/")[::-1]

    # Retornando o dicionário com os dados estruturados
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
