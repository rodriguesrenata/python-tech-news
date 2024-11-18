from tech_news.database import db
from datetime import datetime


# Requisito 7
def search_by_title(title: str):
    # Converte o título para min. e case insensitive
    title = title.lower()

    # Realiza a consulta no banco de dados
    news = db.news.find({"title": {"$regex": title, "$options": "i"}})

    # Retorna a lista de tuplas com título e URL das notícias encontradas
    return [(new["title"], new["url"]) for new in news]


# Requisito 8
def search_by_date(date):
    try:
        # Converte a data para o formato esperado no banco: DD/MM/YYYY
        parsed_date = datetime.strptime(date, "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        # Levanta exceção se a data for inválida
        raise ValueError("Data inválida")
    # Busca notícias no banco com a data convertida
    news = db.news.find({"timestamp": parsed_date})
    # Retorna uma lista de tuplas com título e URL
    return [(new["title"], new["url"]) for new in news]


# Requisito 9
def search_by_category(category: str):
    # Consulta no banco de dados para buscar notícias pela categoria
    news = db.news.find({"category": {"$regex": category, "$options": "i"}})
    # Busca insensível a maiúsculas/minúsculas

    # Retorna a lista de tuplas com título e URL
    return [(new["title"], new["url"]) for new in news]
