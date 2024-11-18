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
def search_by_date(date: str):
    try:
        # Tenta converter a data para o formato correto (DD/MM/YYYY)
        parsed_date = datetime.strptime(date, "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        # Lança uma exceção caso a data seja inválida
        raise ValueError("Data inválida")

    # Consulta no bd para buscar notícias pela data convertida
    news = db.news.find({"date": parsed_date})
    # Retorna a lista de tuplas com título e URL 
    return [(new["title"], new["url"]) for new in news]


# Requisito 9
def search_by_category(category):
    """Seu código deve vir aqui"""
    raise NotImplementedError
