from fastapi import FastAPI
from pydantic import BaseModel
from utils import get_search_dates
import requests
from datetime import datetime

app = FastAPI()

API_TOKEN = "f0b828ab0a7993de777f209074f7e1b2"
BASE_URL = "https://api.travelpayouts.com/aviasales/v3/prices_for_dates"

class EventRequest(BaseModel):
    origin: str
    destination: str
    eventStart: str
    eventTimeZone: str
    currency: str

def get_price(origin, destination, date, currency):
    params = {
        "origin": origin, 
        "destination": destination, 
        "departure_at": date, 
        "currency": currency, 
        "token": API_TOKEN,
        "one_way": "true"
    }
    try:
        r = requests.get(BASE_URL, params=params)
        data = r.json()
        if data.get('success') and data.get('data'):
            return data['data'][0]['price']
    except:
        pass
    return None

@app.post("/v1/event-flight-prices/windows")
async def calculate_prices(req: EventRequest):
    # Получаем структуру окон
    windows_config = get_search_dates(req.eventStart)
    
    final_windows = []
    
    for win in windows_config:
        # Если это вылет (DEPART), меняем местами город отправления и назначения
        if win["type"] == "depart":
            search_origin = req.destination
            search_dest = req.origin
        else:
            search_origin = req.origin
            search_dest = req.destination
            
        price = get_price(search_origin, search_dest, win["date"], req.currency)
        
        # Добавляем объект в итоговый список согласно ТЗ
        final_windows.append({
            "key": win["key"],
            "date": win["date"],
            "price": price
        })
    
    # Итоговый JSON по стандарту из пункта 3.2 ТЗ
    return {
        "origin": req.origin,
        "destination": req.destination,
        "currency": req.currency.upper(),
        "eventStart": req.eventStart,
        "eventTimeZone": req.eventTimeZone,
        "windows": final_windows,
        "meta": {
            "provider": "travelpayouts",
            "generatedAt": datetime.utcnow().isoformat() + "Z"
        }
    }