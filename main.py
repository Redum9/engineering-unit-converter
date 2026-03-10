from logger import Logger
from converters.logic import PressureConverter


@Logger
class ConverterApp:
    def __init__(self):
        self.converter = PressureConverter()

    def run(self):
        print("=== Engineering Unit Converter(Pressure) ===")
        print("Доступні одиниці виміру : pa, bar, atm, psi")

        while True:
            try:
                raw_input = input("\nВведіть дані (наприклад : '100 bar to pa')\n")
                if raw_input == 'exit':
                    break
                parts = raw_input.split()
                if len(parts) != 4 or parts[2] != 'to':
                    print("Помилка! Формат [число] [одиниця] to [одиниця]")
                    continue
                value = float(parts[0])
                from_u, to_u = parts[1], parts[3]
                result = self.converter.convert(value, from_u, to_u)
                print(f"Результат: {value} {from_u} = {result: .4f} {to_u}")
            except ValueError as e:
                print(f"Помилка вводу: {e}. Спробуйте ще раз.")
            except Exception as exc:
                print(f"Виникла непередбачувана помилка: {exc}")
            
if __name__ == "__main__":
    app = ConverterApp()
    app.run()
