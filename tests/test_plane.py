from src.plane import Plane  # замени на путь к твоему файлу


class TestPlane:

    # 1. Тестируем корректное создание объекта
    def test_plane_initialization(self):
        plane = Plane("Russia", "AFL123", 850.5, 10000)
        assert plane.country == "Russia"
        assert plane.callsign == "AFL123"
        assert plane.speed == 850.5
        assert plane.geo_altitude == 10000.0

    # 2. Тестируем валидацию (грязные данные)
    def test_plane_validation_bad_data(self):
        # Передаем None вместо строк и некорректные типы вместо чисел
        plane = Plane(None, "", "быстро", None)

        assert plane.country == "Не передано"
        assert plane.callsign == "Не передано"
        assert plane.speed == 0.0
        assert plane.geo_altitude == 0.0

    # 3. Тестируем сравнение по скорости ( __ge__ : >= )
    def test_plane_comparison_speed(self):
        fast_plane = Plane("RU", "FAST", 900, 5000)
        slow_plane = Plane("RU", "SLOW", 400, 5000)
        equal_plane = Plane("RU", "EQUAL", 900, 5000)

        assert fast_plane >= slow_plane
        assert fast_plane >= equal_plane
        assert not (slow_plane >= fast_plane)

    # 4. Тестируем сравнение по высоте ( __le__ : <= )
    def test_plane_comparison_altitude(self):
        high_plane = Plane("RU", "HIGH", 500, 12000)
        low_plane = Plane("RU", "LOW", 500, 3000)

        assert low_plane <= high_plane
        assert not (high_plane <= low_plane)

    # 5. Тестируем метод to_dict
    def test_to_dict(self):
        plane = Plane("France", "AFR001", 800, 11000)
        expected_dict = {
            "country": "France",
            "callsign": "AFR001",
            "speed": 800.0,
            "geo_altitude": 11000.0,
        }
        assert plane.to_dict() == expected_dict
