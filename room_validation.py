# ==========================================
# ARCHAI - ROOM DIMENSION VALIDATION
# ==========================================


def validate_room_dimensions(rooms, plot_length, plot_width):

    results = []

    # Minimum suggested room areas in square metres.
    # These are prototype thresholds, not building-code standards.

    minimum_areas = {
        "Living Room": 12,
        "Kitchen": 5,
        "Bedroom": 9,
        "Bathroom": 2.5,
        "Parking": 12
    }

    # ======================================
    # 1. CHECK INDIVIDUAL ROOM DIMENSIONS
    # ======================================

    for room in rooms:

        name = room["name"]

        x = room["x"]
        y = room["y"]

        room_width = room["width"]
        room_height = room["height"]

        area = room_width * room_height

        # Check positive dimensions

        if room_width <= 0 or room_height <= 0:

            results.append({
                "Room": name,
                "Check": "Dimensions",
                "Status": "Error",
                "Message": "Room dimensions must be positive."
            })

            continue

        # Check plot boundaries

        if (
            x < 0 or
            y < 0 or
            x + room_width > plot_length or
            y + room_height > plot_width
        ):

            results.append({
                "Room": name,
                "Check": "Plot Boundary",
                "Status": "Error",
                "Message": "Room extends outside the plot."
            })

        else:

            results.append({
                "Room": name,
                "Check": "Plot Boundary",
                "Status": "Pass",
                "Message": "Room is inside the plot."
            })

        # Check minimum area

        room_type = room["type"]

        minimum_area = minimum_areas.get(
            room_type, 0
        )

        if area < minimum_area:

            results.append({
                "Room": name,
                "Check": "Minimum Area",
                "Status": "Warning",
                "Message": (
                    f"Room area is {area:.2f} sq.m. "
                    f"Suggested minimum: {minimum_area} sq.m."
                )
            })

        else:

            results.append({
                "Room": name,
                "Check": "Minimum Area",
                "Status": "Pass",
                "Message": (
                    f"Room area is {area:.2f} sq.m."
                )
            })

    # ======================================
    # 2. CHECK ROOM OVERLAPPING
    # ======================================

    for i in range(len(rooms)):

        room1 = rooms[i]

        for j in range(i + 1, len(rooms)):

            room2 = rooms[j]

            overlap_x = (
                room1["x"] < room2["x"] + room2["width"]
                and
                room1["x"] + room1["width"] > room2["x"]
            )

            overlap_y = (
                room1["y"] < room2["y"] + room2["height"]
                and
                room1["y"] + room1["height"] > room2["y"]
            )

            if overlap_x and overlap_y:

                results.append({
                    "Room": (
                        room1["name"] + " & " + room2["name"]
                    ),
                    "Check": "Overlap",
                    "Status": "Error",
                    "Message": "These rooms overlap."
                })

    return results