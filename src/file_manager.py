import json
from abc import ABC, abstractmethod
from json import JSONDecodeError


class AbstractFileManager(ABC):
    def __init__(self, filename):
        self.filename = filename

    @abstractmethod
    def add_info(self, plane_object):
        pass

    @abstractmethod
    def read_info(self):
        pass

    @abstractmethod
    def delete_info(self, callsign):
        pass


class JSONFileManager(AbstractFileManager):
    """Менеджер для работы с локальным JSON-хранилищем данных о самолетах."""

    # Метод для чтения
    def _load_data(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                return json.load(file)
        except FileNotFoundError, JSONDecodeError:
            return []

    # Метод для сохранения
    def _save_data(self, data):
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

    # Метод для добавления
    def add_info(self, plane_object):
        """Добавляет данные о самолете в файл, если такой записи еще нет."""

        data = self._load_data()

        # Превращаем объект в словарь
        plane_dict = {
            "country": plane_object.country,
            "callsign": plane_object.callsign,
            "speed": plane_object.speed,
            "geo_altitude": plane_object.geo_altitude,
        }

        if plane_dict not in data:
            data.append(plane_dict)
            self._save_data(data)
        return data

    def read_info(self):
        return self._load_data()

    def delete_info(self, callsign):
        """Удаляет самолет по позывному"""

        data = self._load_data()
        # Фильтруем список, оставляя только те самолеты, чей позывной не совпадает
        new_data = [p for p in data if p.get("callsign") != callsign]

        if len(new_data) != len(data):
            self._save_data(new_data)
            return True
        return False
