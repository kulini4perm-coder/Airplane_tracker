from main import user_interface


class MockAPI:
    def get_aeroplanes(self, country):
        # Имитируем ответ OpenSky
        return {
            "states": [
                [
                    "icao",
                    "AFL123",
                    "Russian Federation",
                    None,
                    None,
                    None,
                    None,
                    11000.0,
                    None,
                    850.0,
                ]
            ]
        }


class MockDB:
    def __init__(self, filename):
        self.data = []

    def add_info(self, plane):
        self.data.append(plane.to_dict())

    def read_info(self):
        return self.data


def test_user_interface_flow(mocker, monkeypatch, capsys):
    # 1. Подменяем реальные классы на моки
    mocker.patch("main.APIAdapter", return_value=MockAPI())
    mocker.patch("main.JSONFileManager", return_value=MockDB("fake.json"))

    # 2. Имитируем ввод пользователя:
    # Сначала "1" (запрос), потом название страны "Russia",
    # затем "2" (топ), число "1", и "4" (выход)
    inputs = iter(["1", "Russia", "2", "1", "4"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    # 3. Запускаем интерфейс
    user_interface()

    # 4. Проверяем вывод в консоль
    captured = capsys.readouterr().out
    assert "Данные по Russia успешно обновлены" in captured
    assert "Топ 1 самолетов по высоте" in captured
    assert "AFL123" in captured
