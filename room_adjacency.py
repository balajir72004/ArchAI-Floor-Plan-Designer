import math


def calculate_distance(room1, room2):

    # Find the center of Room 1
    center1_x = room1["x"] + room1["width"] / 2
    center1_y = room1["y"] + room1["height"] / 2

    # Find the center of Room 2
    center2_x = room2["x"] + room2["width"] / 2
    center2_y = room2["y"] + room2["height"] / 2

    # Calculate center-to-center distance
    distance = math.sqrt(
        (center2_x - center1_x) ** 2 +
        (center2_y - center1_y) ** 2
    )

    return round(distance, 2)


def analyze_room_adjacency(rooms):

    results = []

    relationships = [
        ("Living Room", "Kitchen"),
        ("Bedroom", "Bathroom"),
        ("Parking", "Living Room")
    ]

    for room_type1, room_type2 in relationships:

        first_rooms = [
            room for room in rooms
            if room["type"] == room_type1
        ]

        second_rooms = [
            room for room in rooms
            if room["type"] == room_type2
        ]

        for room1 in first_rooms:

            for room2 in second_rooms:

                distance = calculate_distance(room1, room2)

                if distance <= 15:
                    status = "Nearby"
                else:
                    status = "Far"

                results.append({
                    "Room 1": room1["name"],
                    "Room 2": room2["name"],
                    "Distance": distance,
                    "Status": status
                })

    return results