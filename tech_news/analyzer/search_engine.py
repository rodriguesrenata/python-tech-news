from tech_news.database import db


# Requisito 7
def search_by_title(title):
   def search_by_title(title: str):
    # Converte o título para min. e case insensitive
    title = title.lower()

    # Realiza a consulta no banco de dados
    news = db.news.find({"title": {"$regex": title, "$options": "i"}})

    # Retorna a lista de tuplas com título e URL das notícias encontradas
    return [(new["title"], new["url"]) for new in news]


# Requisito 8
def search_by_date(date):
    """Seu código deve vir aqui"""
    raise NotImplementedError


# Requisito 9
def search_by_category(category):
    """Seu código deve vir aqui"""
    raise NotImplementedError
