def score_slot(start_index, duration_slots, priority, preferred_time):
    score = 50

    # Time preference scoring
    if preferred_time == "morning" and start_index < 48:
        score += 15
    elif preferred_time == "afternoon" and 32 <= start_index < 72:
        score += 15
    elif preferred_time == "evening" and start_index >= 64:
        score += 15

    # Priority adjustments
    if priority == "high":
        score += 20
        score -= start_index * 0.2  # prefer earlier
    elif priority == "low":
        score -= 5

    # End of day penalty
    if start_index > 80:
        score -= 10

    return round(score, 2)


def find_best_slots(common_slots, duration_slots, priority, preferred_time):
    best = []

    i = 0
    while i <= len(common_slots) - duration_slots:
        window = common_slots[i:i+duration_slots]

        if all(window):
            slot_score = score_slot(i, duration_slots, priority, preferred_time)
            best.append((i, slot_score))
            i += duration_slots  # Skip redundant scans
        else:
            i += 1

    best.sort(key=lambda x: x[1], reverse=True)
    return best[:3]