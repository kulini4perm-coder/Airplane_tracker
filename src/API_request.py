from abc import ABC, abstractmethod
from typing import Any, Dict, Optional

import requests


class AbstractAdapter(ABC):

    @abstractmethod
    def get_coordinates(self, country):
        pass

    @abstractmethod
    def get_aeroplanes(self, country):
        pass


class APIAdapter(AbstractAdapter):
    """Адаптер для работы с внешними авиационными и географическими API."""

    def __init__(self) -> None:
        self.openstreetmap_url = "https://nominatim.openstreetmap.org/search"
        self.opensky_url = "https://opensky-network.org/api/states/all?"
        self.aeroplanes: Optional[Dict[str, Any]] = None

    def get_coordinates(self, country: str) -> list[float]:
        """Получает координаты для указанной страны."""

        headers_nominatim = {"User-Agent": "test-app/1.0"}
        params_nominatim: Dict[str, Any] = {'country': country, 'format': 'json', 'limit': 1}

        response = requests.get(
            url=self.openstreetmap_url,
            params=params_nominatim,
            headers=headers_nominatim,
        )
        data = response.json()

        if not data:
            raise ValueError(f"Страна '{country}' не найдена.")

        return [float(x) for x in data[0].get("boundingbox")]

    def get_aeroplanes(self, country: str) -> dict:
        """Запрашивает данные о самолетах в воздушном пространстве страны."""

        coords = self.get_coordinates(country)
        params: Dict[str, float] = {
            "lamin": coords[0],
            "lamax": coords[1],
            "lomin": coords[2],
            "lomax": coords[3],
        }

        response = requests.get(self.opensky_url, params=params)

        if response.status_code != 200:
            return {"error": "API OpenSky недоступен"}

        data = response.json()
        self.aeroplanes = data if isinstance(data, dict) else {}
        return self.aeroplanes
