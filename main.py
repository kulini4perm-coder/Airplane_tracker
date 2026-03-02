from src.API_request import APIAdapter
from src.file_manager import JSONFileManager
from src.plane import Plane


def user_interface():
    # Инициализируем наши инструменты
    api = APIAdapter()
    db = JSONFileManager("data/planes.json")

    print("=== Система мониторинга авиапространства ===")

    while True:
        print("\nДоступные действия:")
        print("1. Запросить данные по стране (OpenSky)")
        print("2. Показать Топ N самых высоких самолетов")
        print("3. Найти самолеты по стране регистрации (из файла)")
        print("4. Выход")

        choice = input("\nВыберите пункт: ")

        if choice == "1":
            country_name = input(
                "Введите название страны (на англ., например, France): "
            )
            try:
                # 1. Получаем "сырые" данные через API
                raw_data = api.get_aeroplanes(country_name)

                # 2. Превращаем сырой JSON в объекты Plane
                # В OpenSky: [2] - origin_country, [1] - callsign, [9] - velocity, [7] - geo_altitude
                if raw_data and "states" in raw_data and raw_data["states"]:
                    for state in raw_data["states"]:
                        new_plane = Plane(
                            country=state[2],
                            callsign=state[1],
                            speed=state[9],
                            geo_altitude=state[7],
                        )
                        db.add_info(new_plane)
                    print(f"Данные по {country_name} успешно обновлены в файле.")
                else:
                    print(
                        "В этом регионе сейчас нет самолетов или API вернул пустой ответ."
                    )
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choice == "2":
            n = int(input("Сколько самолетов вывести (N)? "))
            all_planes_data = db.read_info()
            # Превращаем словари из файла обратно в объекты Plane для сравнения
            objects = [Plane(**p) for p in all_planes_data]

            # Сортируем объекты (используем нашу логику сравнения высоты)
            # Так как мы не использовали @total_ordering, воспользуемся ключом sort
            objects.sort(key=lambda x: x.geo_altitude, reverse=True)

            print(f"\nТоп {n} самолетов по высоте:")
            for p in objects[:n]:
                print(p)

        elif choice == "3":
            search_country = input("Введите страну регистрации для поиска: ")
            all_planes_data = db.read_info()
            results = [
                p
                for p in all_planes_data
                if p["country"].lower() == search_country.lower()
            ]

            if results:
                for r in results:
                    print(f"Позывной: {r['callsign']}, Скорость: {r['speed']}")
            else:
                print("Ничего не найдено.")

        elif choice == "4":
            break


if __name__ == "__main__":
    user_interface()
