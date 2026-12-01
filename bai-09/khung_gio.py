def parse_hour(text):
    if not isinstance(text, str):
        return None
    cleaned = text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        return None

    hour_part = cleaned[:2]
    minute_part = cleaned[3:]
    if not (hour_part.isdigit() and minute_part.isdigit()):
        return None

    hour = int(hour_part)
    minute = int(minute_part)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0

    for item in times:
        hour = parse_hour(item)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1

    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)

    best_hour = -1
    max_orders = 0

    for hour in range(24):
        if counts[hour] > max_orders:
            max_orders = counts[hour]
            best_hour = hour

    if best_hour == -1 or max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."

    start_label = f"{best_hour:02d}:00 - {best_hour:02d}:59"
    return f"Giờ cao điểm: {start_label} ({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."