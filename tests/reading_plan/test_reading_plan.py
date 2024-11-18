import pytest
from requests import patch
from tech_news.analyzer.reading_plan import ReadingPlanService  # noqa: F401, E261, E501


mock_news = [
        {"title": "Notícia 1", "reading_time": 4},
        {"title": "Notícia 2", "reading_time": 3},
        {"title": "Notícia 3", "reading_time": 10},
        {"title": "Notícia 4", "reading_time": 15},
        {"title": "Notícia 5", "reading_time": 12},
    ]


def test_reading_plan_group_news():
    # Teste de exceção com tempo inválido
    with pytest.raises(
        ValueError, match="Valor 'available_time' deve ser maior que zero"
    ):
        ReadingPlanService.group_news_for_available_time(-1)

    # Resultado esperado
    expected_result = {
        "readable": [
            {
                "chosen_news": [
                    ("Notícia 2", 3),
                    ("Notícia 1", 4)
                ],
                "unfilled_time": 3,
            },
            {
                "chosen_news": [
                    ("Notícia 3", 10)
                ],
                "unfilled_time": 0,
            },
        ],
        "unreadable": [
            ("Notícia 4", 15),
            ("Notícia 5", 12),
        ],
    }

    # Mock e teste do resultado
    with patch('tech_news.database.find_news', return_value=mock_news):
        result = ReadingPlanService.group_news_for_available_time(10)
        assert result == expected_result
        