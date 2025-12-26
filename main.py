import requests
from utils import get_search_dates

# ТВОИ НАСТРОЙКИ
API_TOKEN = "f0b828ab0a7993de777f209074f7e1b2"
BASE_URL = "https://api.travelpayouts.com/aviasales/v3/prices_for_dates"

def get_min_price_for_window(origin, destination, date, currency):
    params = {
        "origin": origin,
        "destination": destination,
        "departure_at": date,
        "currency": currency,
        "token": API_TOKEN
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        
        if response.status_code != 200:
            print(f"Ошибка API (Код {response.status_code})")
            return None

        data = response.json()
        if data.get('success') and data.get('data'):
            # Берем самую первую (самую дешевую) цену из списка
            return data['data'][0]['price']
    except Exception as e:
        print(f"Произошла ошибка при запросе: {e}")
    
    return None

def main():
    # 1. Входные данные (как в твоем ТЗ)
    origin = "MOW"        # Поменяли на Москву для теста
    destination = "IST"   # Поменяли на Стамбул для теста
    event_start = "2026-03-12T19:00:00"
    currency = "rub"      # Вот эта строчка, которую "терял" Python!
    
    print(f"--- Запуск поиска для {origin} -> {destination} ---")
    
    # 2. Получаем 6 окон через твою функцию из utils.py
    search_windows = get_search_dates(event_start)
    
    results = {}

    # 3. Цикл поиска
    for window_name, date in search_windows.items():
        print(f"Проверяю окно {window_name} (дата {date})...")
        price = get_min_price_for_window(origin, destination, date, currency)
        results[window_name] = price

    # 4. Итоговый вывод
    print("\n--- ФИНАЛЬНЫЙ ОТЧЕТ ---")
    for win, pr in results.items():
        if pr:
            print(f"[{win}]: {pr} {currency.upper()}")
        else:
            print(f"[{win}]: Билетов не найдено")

if __name__ == "__main__":
    main()