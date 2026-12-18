raw_packets = [
    {"sat_id": "SAT-1", "temp_c": "42.5", "status": "OK"},
    {"sat_id": "SAT-2", "temp_c": None, "status": "OK"},
    {"sat_id": "SAT-1", "temp_c": 88.1, "status": "WARN"},
    {"sat_id": "SAT-3", "temp_c": "15.0", "status": "ERR"},
    {"sat_id": "SAT-4", "status": "OK"},
    {"sat_id": "SAT-1", "temp_c": "N/A", "status": "OK"},
]


def parse_valid_temps(packets: list[dict]) -> dict[str, list[float]]:
    valid_temps = {}
    for packet in packets:
        sat_id = packet.get("sat_id")
        raw_temp = packet.get("temp_c")
        status = packet.get("status")

        if sat_id is None or status == "ERR":
            continue
        
        try:
            temp = float(raw_temp)
        except (ValueError, TypeError):
            continue
        if sat_id not in valid_temps:
            valid_temps[sat_id] = []
        valid_temps[sat_id].append(temp)
    return valid_temps

print(parse_valid_temps(raw_packets))
                
        
