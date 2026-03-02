import pytest

from src.API_request import APIAdapter  # замени на имя своего файла


@pytest.fixture
def adapter():
    return APIAdapter()


class TestAPIAdapter:

    # 1. Тестируем получение координат
    def test_get_coordinates_success(self, adapter, mocker):
        mock_data = [{"boundingbox": ["55.0", "56.0", "37.0", "38.0"]}]
        mocker.patch("requests.get").return_value.json.return_value = mock_data

        result = adapter.get_coordinates("Russia")

        assert result == [55.0, 56.0, 37.0, 38.0]
        assert isinstance(result[0], float)

    def test_get_coordinates_not_found(self, adapter, mocker):
        mocker.patch("requests.get").return_value.json.return_value = []

        with pytest.raises(ValueError, match="Страна 'Atlantis' не найдена"):
            adapter.get_coordinates("Atlantis")

    # 2. Тестируем получение самолетов
    def test_get_aeroplanes_success(self, adapter, mocker):
        # Мокаем координаты, чтобы не вызывать Nominatim
        mocker.patch.object(
            adapter, "get_coordinates", return_value=[50.0, 51.0, 30.0, 31.0]
        )

        # Мокаем ответ OpenSky
        mock_response = mocker.Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"states": [["icao24", "callsign"]]}
        mocker.patch("requests.get", return_value=mock_response)

        result = adapter.get_aeroplanes("любая_страна")

        assert "states" in result
        assert result["states"][0][1] == "callsign"

    def test_get_aeroplanes_api_error(self, adapter, mocker):
        mocker.patch.object(adapter, "get_coordinates", return_value=[0, 0, 0, 0])

        mock_response = mocker.Mock()
        mock_response.status_code = 500  # Симулируем ошибку сервера
        mocker.patch("requests.get", return_value=mock_response)

        result = adapter.get_aeroplanes("Russia")
        assert result == {"error": "API OpenSky недоступен"}
