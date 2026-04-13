from datetime import datetime, timedelta

def calculate_days_left(deadline):
    today = datetime.now().date()
    exam = datetime.strptime(deadline, "%Y-%m-%d").date()
    return max(1, (exam - today).days)

def generate_schedule(subject, units, deadline, hours_per_day):
    days = calculate_days_left(deadline)
    units_per_day = max(1, units // days)

    schedule = []
    current_day = datetime.now().date()
    unit_counter = 1

    for i in range(days):
        tasks = []
        hours_used = 0

        while hours_used < hours_per_day and unit_counter <= units:
            tasks.append(f"{subject} - Unit {unit_counter}")
            unit_counter += 1
            hours_used += 1

        schedule.append({
            "date": current_day.strftime("%Y-%m-%d"),
            "tasks": tasks
        })

        current_day += timedelta(days=1)

    # Add revision day
    schedule.append({
        "date": current_day.strftime("%Y-%m-%d"),
        "tasks": [f"{subject} - Revision"]
    })

    return schedule