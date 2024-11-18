from tech_news.analyzer.reading_plan import ReadingPlanService  # noqa: F401, E261, E501
from tech_news.analyzer.reading_plan import ReadingPlanService
#from requests import patch
from unittest.mock import patch
import pytest


# Dados de mock para o teste
mock_news = [
    {"title": "Notícia 1", "reading_time": 4},
    {"title": "Notícia 2", "reading_time": 3},
    {"title": "Notícia 3", "reading_time": 10},
    {"title": "Notícia 4", "reading_time": 15},
    {"title": "Notícia 5", "reading_time": 12},
]


def test_reading_plan_group_news():
    # Testando a exceção se o valor de available_time for menor ou igual a zero
    with pytest.raises(ValueError, match="Valor 'available_time' deve ser maior que zero"):
        ReadingPlanService.group_news_for_available_time(-1)

    # Definindo o resultado esperado
    expected_result = {
        "readable": [
            {"chosen_news": [("Notícia 2", 3)], "unfilled_time": 0},  # Deveria preencher o tempo restante com a notícia
            {"chosen_news": [("Notícia 1", 4)], "unfilled_time": 3},  # Notícia que ocupa 4 minutos com 3 restantes
        ],
        "unreadable": [
            ("Notícia 3", 10),
            ("Notícia 4", 15),
            ("Notícia 5", 12),
        ],
    }

    # Mockando o retorno de find_news para não depender do banco de dados
    with patch('tech_news.database.find_news', return_value=mock_news):
        # Chamada real da função que está sendo testada
        result = ReadingPlanService.group_news_for_available_time(7)

        # Validando o resultado esperado com o retorno da função
        assert result == expected_result