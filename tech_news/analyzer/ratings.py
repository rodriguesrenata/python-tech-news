from tech_news.database import db
from collections import Counter


# Requisito 10
def top_5_categories():
    # Busca todas as notícias no banco de dados
    news = db.news.find({}, {"category": 1, "_id": 0})
    
    # Extraímos as categorias das notícias
    categories = [new["category"] for new in news if "category" in new]
    
    if not categories:
        return []  # Se não houver categorias, retorna uma lista vazia

    # Conta a frequência de cada categoria
    category_counts = Counter(categories)
    
    # Ordena as categorias por frequência (em ordem decrescente) e por nome em caso de empate
    top_categories = [category for category, _ in category_counts.most_common()]
    
    # Se houver menos de 5 categorias, retorna todas elas
    return sorted(top_categories[:5])  # Garantir que as 5 primeiras estejam ordenadas
