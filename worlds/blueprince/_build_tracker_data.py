
import json
import re

from pathlib import Path
from data_rooms import *
from constants import ITEMS_BY_GROUPS


def get_current_items_json() -> list:
    with open("worlds/blueprince/tracker/items/items.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    return data

def get_room_list() -> list:
    return list(rooms.keys())

def build_room_data(room_name: str) -> dict:

    code = room_name

    icon_type = "toggle"

    progressive_count = 0
    
    if room_name in ["Entrance Hall", "Antechamber", "Room 46"]:
        icon_type = "static"

    if "Classroom" in room_name:
        room_name = "Classroom"
        code = "Progressive Classroom"
        icon_type = "progressive"
        progressive_count = 9

    if room_name == "Room 8":
        code = "KEY 8"

    if room_name == "Secret Garden":
        code = "SECRET GARDEN KEY"
    
    file_name = room_name.lower().replace("-", "").replace(" ", "").replace("'", "")

    directory = Path("worlds/blueprince/tracker/images/items/")
    pattern = re.compile(f"{file_name}.*", re.IGNORECASE)

    matching_files = [
        file for file in directory.iterdir() 
        if file.is_file() and pattern.search(file.name)
    ]

    

    image_path = ""

    if matching_files:
        image_path = f"images/items/{matching_files[0].name}"
    else:
        raise FileNotFoundError(f"No matching image found for room: {room_name}")

    if icon_type == "progressive":
        return {
            "name": room_name,
            "type": icon_type,
            "stages": [
                {
                    "img": image_path,
                    "codes": code,
                    "inherit_codes": True
                } for _ in range(progressive_count)
            ]
        }
    
    return {
        "name": room_name,
        "type": icon_type,
        "img": image_path,
        "codes": code
    }

def normalize_room_name(room_name: str) -> str:
    if room_name in rooms:
        return room_name

    if room_name == "KEY 8":
        return "Room 8"

    if room_name == "SECRET GARDEN KEY":
        return "Secret Garden"

    if room_name == "Progressive Classroom":
        return "Classroom 1"

    if "Classroom" in room_name:
        return "Classroom 1"

    raise ValueError(f"Unknown room name: {room_name}")

def main():
    items = get_current_items_json()

    room_list = get_room_list()
    room_data = [build_room_data(room) for room in room_list if room not in ["Classroom 1", "Classroom 2", "Classroom 3", "Classroom 4", "Classroom 5", "Classroom 6", "Classroom 7", "Classroom 8"]]

    room_data.sort(key=lambda x: rooms[normalize_room_name(x["name"])][ROOM_ITEM_ID_KEY] if ROOM_ITEM_ID_KEY in rooms[normalize_room_name(x["name"])] else float('inf'))

    with open("worlds/blueprince/tracker/items/items.json", "w", encoding="utf-8") as file:
        json.dump(room_data, file, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    main()