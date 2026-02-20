from datetime import datetime, timedelta

def slot_to_time(slot_index):
    base = datetime(2024, 1, 1)
    time = base + timedelta(minutes=slot_index * 15)
    return time.strftime("%H:%M")