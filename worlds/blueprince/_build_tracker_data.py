
import json
import re
from pathlib import Path

def get_current_items_json() -> list:
    with open("worlds/blueprince/tracker/items/Items.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    return data

def get_current_locations_jsons() -> dict[str, list]:
    jsons = {}
    for file_path in Path("worlds/blueprince/tracker/locations").glob("*.json"):
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            jsons[file_path.stem] = data

    if "NotPlaced" not in jsons:
        jsons["NotPlaced"] = []
    return jsons

def write_locations_json(locations: dict[str, list]) -> None:
    for name, data in locations.items():
        with open(f"worlds/blueprince/tracker/locations/{name}.json", "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

def load_other_locations_data(location_files: dict[str, list]) -> dict[str, list]:

    locations_to_add = {}

    with open("worlds/blueprince/tracker/location_region_notes.md", "r", encoding="utf-8") as file:
        for line in file:
            line = line.split(": ")
            loc = line[0].strip()
            regions = [r.strip() for r in line[1].split(",")]

            for region in regions:
                if region not in locations_to_add:
                    locations_to_add[region] = []
                locations_to_add[region].append(loc)

    # print(f"Locations to add: {locations_to_add}")

    for locs in locations_to_add.keys():
        if locs not in [j["name"] for k in location_files.values() for j in k]:
            location_files["NotPlaced"].append({
                "name": locs, 
                "children": 
                [{
                    "name": locs,
                    "map_locations": [
                        {
                            "map": "NotPlaced",
                            "x": 0,
                            "y": 0
                        }
                    ],
                    "sections": []
                }]
                })
            print(f"Added location '{locs}' to 'NotPlaced'")

    for locations in location_files.values():
        for l in locations:
            if l["name"] in locations_to_add:
                for l2add in locations_to_add[l["name"]]:
                    if not any(s for s in l["children"][0]["sections"] if s["name"] == l2add):
                        l["children"][0]["sections"].append({"name": l2add, "item_count": 1})
                    # else:
                    #     print(f"Section '{l2add}' already exists in location '{l['name']}'")
                locations_to_add[l["name"]] = []

    return location_files   

def main():
    locations = get_current_locations_jsons()
    locations = load_other_locations_data(locations)
    write_locations_json(locations)
    


if __name__ == "__main__":
    main()