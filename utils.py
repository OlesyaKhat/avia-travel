from datetime import datetime, timedelta

def get_search_dates(event_start_str):
    event_dt = datetime.fromisoformat(event_start_str)
    event_date = event_dt.date()
    
    # Формируем 6 окон согласно пунктам 4.1 и 4.2 ТЗ
    windows = [
        {"key": "ARRIVE_MINUS_2D", "date": str(event_date - timedelta(days=2)), "type": "arrive"},
        {"key": "ARRIVE_MINUS_1D", "date": str(event_date - timedelta(days=1)), "type": "arrive"},
        {"key": "ARRIVE_EVENT_DAY", "date": str(event_date), "type": "arrive"},
        {"key": "DEPART_EVENT_DAY", "date": str(event_date), "type": "depart"},
        {"key": "DEPART_PLUS_1D", "date": str(event_date + timedelta(days=1)), "type": "depart"},
        {"key": "DEPART_PLUS_2D", "date": str(event_date + timedelta(days=2)), "type": "depart"},
    ]
    return windows