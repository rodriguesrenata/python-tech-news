from tech_news.database import db
from collections import Counter


# Requisito 10
def top_5_categories():
    # Busca todas as notícias no banco de dados, 
    # pegando apenas o campo "category"
    news = db.news.find({}, {"category": 1, "_id": 0})
    # Extraímos as cat das notícias, verifi se a chave "category" existe
    categories = [
        new["category"] for new in news if "category" in new
    ]
    # Caso não haja nenhuma categoria encontrada, retor. lista 0
    if not categories:
        return []
    # Conta a frequência de cada categoria
    category_counts = Counter(categories)
    # Ordena as categorias primeiro por frequência (decrescente),
    # depois por nome em caso de empate
    top_categories = sorted(
        category_counts.keys(),
        key=lambda cat: (-category_counts[cat], cat)
    )
    # Se houver menos de 5 categorias, retorna todas elas ordenadas
    return top_categories[:5]
