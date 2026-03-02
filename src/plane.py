class Plane:
    """Представляет объект самолета с валидацией данных и логикой сравнения."""

    def __init__(self, country, callsign, speed, geo_altitude):
        """Инициализирует объект Plane и выполняет автоматическую валидацию типов."""

        # Валидируем данные при создании объекта
        self.country = self.__validate_str(country)
        self.callsign = self.__validate_str(callsign)
        self.speed = self.__validate_num(speed)
        self.geo_altitude = self.__validate_num(geo_altitude)

    # Сравнение ПО СКОРОСТИ (больше или равно)
    def __ge__(self, other):
        if not isinstance(other, Plane):
            return NotImplemented
        return self.speed >= other.speed

    # Сравнение ПО ВЫСОТЕ (меньше или равно)
    def __le__(self, other):
        if not isinstance(other, Plane):
            return NotImplemented

        return self.geo_altitude <= other.geo_altitude

    def to_dict(self):
        """Преобразует объект самолета в словарь для сериализации в JSON."""

        return {
            "country": self.country,
            "callsign": self.callsign,
            "speed": self.speed,
            "geo_altitude": self.geo_altitude,
        }

    @staticmethod
    def __validate_str(string):
        if not isinstance(string, str) or not string:
            return "Не передано"
        return string.strip()

    @staticmethod
    def __validate_num(value):
        if not isinstance(value, (float, int)):
            return 0.0
        return float(value)

    # Добавим __repr__, чтобы в консоли было удобно видеть объекты
    def __repr__(self):
        return f"[{self.callsign}] Speed: {self.speed}, Alt: {self.geo_altitude}"
