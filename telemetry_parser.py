import json 
from pathlib import Path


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

        
def load_telemetry(file_path: Path) -> list[dict]:

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)
    return data


def summarize_temps(valid_temps: dict[str, list[float]]) -> dict[str, dict]: 
    summary = {}      
    for sat_id, temps in valid_temps.items():
        if not temps:
            continue

        count = len(temps)
        avg_temp = round(sum(temps) / count, 2)
        max_temp = max(temps)

        summary[sat_id] = {
            "count": count,
            "avg_c": avg_temp,
            "max_c": max_temp,
            "overheating": max_temp > 85
        }
        
    return summary


if __name__ == "__main__":
    input_path = Path("raw_telemetry.json")
    output_path = Path("telemetry_report.json")

    raw_packets = load_telemetry(input_path)
    valid_temps = parse_valid_temps(raw_packets)
    report = summarize_temps(valid_temps)

    with open(output_path, 'w', encoding="utf-8") as file:
        json.dump(report, file, indent=2)
        print(f"Report saved to {output_path}")