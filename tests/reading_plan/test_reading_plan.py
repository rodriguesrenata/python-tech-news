import pytest
from requests import patch
from tech_news.analyzer.reading_plan import ReadingPlanService  # noqa: F401, E261, E501


def test_reading_plan_group_news():
    # Mock para a função find_news
    mock_news = [
        {"title": "Notícia 1", "reading_time": 4},
        {"title": "Notícia 2", "reading_time": 3},
        {"title": "Notícia 3", "reading_time": 10},
        {"title": "Notícia 4", "reading_time": 15},
        {"title": "Notícia 5", "reading_time": 12},
    ]

    with patch("tech_news.database.find_news", return_value=mock_news):
        # Cenário 1: Parâmetro inválido
        with pytest.raises(
            ValueError, match="Valor 'available_time' deve ser maior que zero"
        ):
            ReadingPlanService.group_news_for_available_time(0)

        with pytest.raises(
            ValueError, match="Valor 'available_time' deve ser maior que zero"
        ):
            ReadingPlanService.group_news_for_available_time(-1)

        with pytest.raises(
            ValueError, match="Valor 'available_time' deve ser maior que zero"
        ):
            ReadingPlanService.group_news_for_available_time("abc")

        # Cenário 2: Retorno válido
        result = ReadingPlanService.group_news_for_available_time(10)

        # Verifica agrupamento 'readable'
        assert "readable" in result
        assert "unreadable" in result

        # Verifica as notícias 'readable'
        readable = result["readable"]
        assert len(readable) == 2  # Dois grupos em 'readable'
        assert readable[0]["unfilled_time"] == 3
        assert readable[0]["chosen_news"] == [
            ("Notícia 1", 4),
            ("Notícia 2", 3),
        ]
        assert readable[1]["unfilled_time"] == 0
        assert readable[1]["chosen_news"] == [
            ("Notícia 3", 10),
        ]

        # Verifica as notícias 'unreadable'
        unreadable = result["unreadable"]
        assert unreadable == [
            ("Notícia 4", 15),
            ("Notícia 5", 12),
        ]
