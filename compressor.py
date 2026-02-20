SLOTS_PER_DAY = 96  # 15-min resolution

def compress_calendar(busy_intervals):
    slots = [1] * SLOTS_PER_DAY

    for interval in busy_intervals:
        start_hour, end_hour = interval
        start_slot = int(start_hour * 4)
        end_slot = int(end_hour * 4)

        for i in range(start_slot, end_slot):
            if 0 <= i < SLOTS_PER_DAY:
                slots[i] = 0

    return slots


def combine_calendars(calendars):
    combined = [1] * SLOTS_PER_DAY

    for calendar in calendars:
        for i in range(SLOTS_PER_DAY):
            combined[i] &= calendar[i]  # Bitwise AND

    return combined