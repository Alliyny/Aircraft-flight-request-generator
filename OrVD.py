from dataclasses import dataclass


@dataclass
class FlightApplication:
    """Класс для хранения данных заявки на перелет"""
    # ИНФОРМАЦИЯ ЗАЯВКИ
    op_indx_VS: str = ""
    flight_rules_types: str = ""
    type_VS_aircraft_category: str = ""
    communication_navigation_equip: str = ""
    departure_airport: str = ""
    etd: str = ""
    cruise_speed: str = ""
    route: str = ""
    destination_airport: str = ""
    eta: str = ""
    alternate_airports: str = ""
    special_notes: str = ""


class FlightApplicationGenerator:
    def print_header(self):
        print("=" * 60)
        print("       ГЕНЕРАТОР ЗАЯВКИ НА ПЕРЕЛЕТ ВОЗДУШНОГО СУДНА")
        print("=" * 60)
        print()
        print('               FPLKursant 2025.12.1 by KHRAMOV D.S., BUNAKOV D.A., ZALESOV E.A.')


    def input_aircraft_info(self):
        self.type_send = input("ТИП СООБЩЕНИЯ: ").upper()
        self.op_indx_VS = input("ОПОЗНОВАТЕЛЬНЫЙ ИНДЕКС ВОЗДУШНОГО СУДНА: ").upper()
        self.flight_rules_types = input("ПРАВИЛА ПОЛЕТОВ И ТИП ПОЛЕТА: ").upper()
        self.type_VS_aircraft_category = input("КОЛИЧЕСТВО, ТИП ВОЗДУШНЫХ СУДОВ И КАТЕГОРИЯ ТУРБУЛЕНТНОСТИ СЛЕДА: ").upper()
        self.communication_navigation_equip = input("ОБОРУДОВАНИЕ И ВОЗМОЖНОСТИ: ").upper()
        self.departure_airport = input("АЭРОДРОМ ВЫЛЕТА (код ICAO): ").upper()
        self.etd = input("ВРЕМЯ ВЫЛЕТА (UTC, например 0830): ")
        self.cruise_speed = input("КРЕЙСЕРСКАЯ СКОРОСТЬ/ЭШЕЛОН ПОЛЕТА: ").upper()
        print("Введите маршрут полета (можно использовать SID, STAR, airways, waypoints)")
        print("Пример: DME SID TOMOK UN870 RIVKA STAR")
        self.route = input("МАРШРУТ ПОЛЕТА: ").upper()
        self.destination_airport = input("АЭРОДРОМ НАЗНАЧЕНИЯ (код ICAO): ").upper()
        self.eta = input("ОБЩЕЕ РАСЧЕТНОЕ ИСТЕКШЕЕ ВРЕМЯ (UTC, например 1430): ")

        self.alternate_airports = []
        for i in range(1, 3):
            airport = input(f"  ЗАПАСНОЙ АЭРОДРОМ {i} (код ICAO, Enter для пропуска): ").upper()
            if airport:
                self.alternate_airports.append(airport)

        print("ПРОЧАЯ ИНФОРМАЦИЯ")
        print("(Enter для пропуска)")
        self.special_notes = input("ПРОЧАЯ ИНФОРМАЦИЯ: ").upper()

    def generate_application_text(self) -> str:
        """Генерация текста заявки"""
        # ВИД ЗАЯВКИ
        text = []
        text.append(f"   ({self.type_send}-{self.op_indx_VS}-{self.flight_rules_types}")
        text.append(f"   -{self.type_VS_aircraft_category}")
        text.append(f"   -{self.communication_navigation_equip}")
        text.append(f"   -{self.departure_airport} {self.etd}")
        text.append(f"   -{self.cruise_speed} {self.route}")
        text.append(f"   -{self.destination_airport} {self.eta} {' '.join(self.alternate_airports)}")
        text.append(f"   -{self.special_notes})")
        text.append("")

        return '\n'.join(text)

    def save_to_file(self, text: str):
        """Сохранение заявки в файл"""
        print("ВВЕДИТЕ НАЗВАНИЕ ФАЙЛА:")
        fname = input()
        filename = f"{fname}.txt"
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"\n✓ ЗАЯВКА УСПЕШНО СОРАНЕНА В ФАЙЛ: {filename}")
        except Exception as e:
            print(f"\n✗ ОШИБКА ПРИ СОХРАНЕНИИ ФАЙЛА: {e}")

    def run(self):
        """Основной метод запуска генератора"""
        self.print_header()

        # Последовательный ввод всех разделов
        self.input_aircraft_info()

        # Генерация и сохранение
        application_text = self.generate_application_text()

        print("\n" + "=" * 60)
        print("ПРЕДПРОСМОТР ЗАЯВКИ:")
        print("=" * 60)
        print(application_text)

        # Подтверждение сохранения
        save = input("\nСОХРАНИТЬ ЗАЯВКУ В ФАЙЛ? (д/н): ").strip().lower()
        if save in ['д', 'y', 'yes', 'да']:
            self.save_to_file(application_text)
        else:
            print("ЗАЯВКА НЕ СОХРАНЕНА.")


def main():
    """Основная функция программы"""
    try:
        generator = FlightApplicationGenerator()
        generator.run()
    except KeyboardInterrupt:
        print("\n\nПРОГРАММА ПРЕРВАНА ПОЛЬЗОВАТЕЛЕМ.")
    except Exception as e:
        print(f"\nПРОИЗОШЛА ОШИБКА: {e}")


if __name__ == "__main__":
    main()
