from fastapi import FastAPI
from models import MeetingRequest
from compressor import compress_calendar, combine_calendars
from optimizer import find_best_slots
from utils import slot_to_time
from llm_agent import generate_reasoning

app = FastAPI(title="Intelligent Scheduling Agent")


@app.post("/schedule")
def schedule_meeting(request: MeetingRequest):

    compressed_calendars = []

    for cal in request.calendars:
        compressed = compress_calendar(cal.busy_intervals)
        compressed_calendars.append(compressed)

    common_slots = combine_calendars(compressed_calendars)

    duration_slots = request.duration_minutes // 15

    best = find_best_slots(
        common_slots,
        duration_slots,
        request.priority,
        request.preferred_time
    )

    results = []

    for start_index, score in best:
        start_time = slot_to_time(start_index)
        end_time = slot_to_time(start_index + duration_slots)

        results.append({
            "start_time": start_time,
            "end_time": end_time,
            "score": score
        })

    try:
        reasoning = generate_reasoning(results)
    except:
        reasoning = "Auto-generated reasoning unavailable."

    return {
        "best_slots": results,
        "reasoning_summary": reasoning
    }