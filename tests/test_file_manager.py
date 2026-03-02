import json

import pytest

from src.file_manager import JSONFileManager


# Создаем мок-объект самолета, чтобы не зависеть от класса Plane
class MockPlane:
    def __init__(self, country, callsign, speed, alt):
        self.country = country
        self.callsign = callsign
        self.speed = speed
        self.geo_altitude = alt


@pytest.fixture
def temp_file(tmp_path):
    # Создаем путь к временному файлу
    return tmp_path / "test_planes.json"


@pytest.fixture
def manager(temp_file):
    return JSONFileManager(str(temp_file))


class TestJSONFileManager:

    def test_add_info_new_plane(self, manager, temp_file):
        plane = MockPlane("Russia", "SU123", 800, 10000)
        manager.add_info(plane)

        # Проверяем, что файл создался и данные внутри верны
        with open(temp_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        assert len(data) == 1
        assert data[0]["callsign"] == "SU123"

    def test_add_info_duplicate(self, manager):
        plane = MockPlane("Russia", "SU123", 800, 10000)
        manager.add_info(plane)
        manager.add_info(plane)  # Пробуем добавить дубликат

        data = manager.read_info()
        assert len(data) == 1  # В списке всё еще один самолет

    def test_read_info_empty_or_no_file(self, manager):
        # Файла еще нет, должен вернуть пустой список
        assert manager.read_info() == []

    def test_delete_info_success(self, manager):
        plane = MockPlane("France", "AF456", 700, 9000)
        manager.add_info(plane)

        result = manager.delete_info("AF456")

        assert result is True
        assert len(manager.read_info()) == 0

    def test_delete_info_not_found(self, manager):
        plane = MockPlane("France", "AF456", 700, 9000)
        manager.add_info(plane)

        result = manager.delete_info("NON-EXISTENT")

        assert result is False
        assert len(manager.read_info()) == 1

    def test_load_corrupted_json(self, temp_file, manager):
        # Записываем в файл битый JSON
        temp_file.write_text("это не json", encoding="utf-8")

        # Должен сработать JSONDecodeError и вернуться пустой список
        assert manager.read_info() == []
