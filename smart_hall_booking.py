def smart_hall_booking(requests):
    sorted_requests = sorted(requests, key=lambda x: x[2])
    accepted = []
    last_finish_time = 0

    for lecture, start, finish in sorted_requests:
        if start >= last_finish_time:
            accepted.append((lecture, start, finish))
            last_finish_time = finish

    return accepted


requests = [
    ("Algorithms", 9, 11),
    ("Data Structures", 10, 12),
    ("Operating Systems", 11, 13),
    ("Database", 12, 14),
    ("Networks", 13, 15),
    ("AI", 14, 16),
]

booked_lectures = smart_hall_booking(requests)

print("Total accepted lectures:", len(booked_lectures))
for lecture, start, finish in booked_lectures:
    print(f"{lecture}: {start}:00 - {finish}:00")
