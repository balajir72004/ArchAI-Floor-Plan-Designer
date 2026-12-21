import math


# ==========================================================
# SMART LAYOUT ENGINE V4
# ==========================================================


# ==========================================================
# 1. BUILD ROOM LAYOUT
# ==========================================================

def build_layout(
    rooms,
    length,
    width,
    columns,
    space_factor=0.92
):

    if not rooms:
        return []

    # Reserve some plot space for open areas
    usable_length = length * space_factor
    usable_width = width * space_factor

    # Center the layout inside the plot
    start_x = (length - usable_length) / 2
    start_y = (width - usable_width) / 2

    # Divide rooms into rows
    rows = []

    for i in range(0, len(rooms), columns):

        rows.append(
            rooms[i:i + columns]
        )

    # Calculate row weights
    row_weights = []

    for row in rows:

        maximum_weight = max(
            room["weight"] for room in row
        )

        row_weights.append(maximum_weight)

    total_weight = sum(row_weights)

    if total_weight <= 0:
        return []

    # Calculate row heights
    row_heights = []

    for weight in row_weights:

        row_height = (
            weight / total_weight
        ) * usable_width

        row_heights.append(row_height)

    final_rooms = []

    current_y = start_y

    # Position each room
    for row_index, row in enumerate(rows):

        row_height = row_heights[row_index]

        total_row_weight = sum(
            room["weight"] for room in row
        )

        current_x = start_x

        for room in row:

            room_width = (
                room["weight"] / total_row_weight
            ) * usable_length

            area = room_width * row_height

            final_rooms.append({

                "name": room["name"],

                "type": room["type"],

                "x": current_x,

                "y": current_y,

                "width": room_width,

                "height": row_height,

                "area": area

            })

            current_x += room_width

        current_y += row_height

    return final_rooms


# ==========================================================
# 2. CALCULATE DISTANCE BETWEEN ROOMS
# ==========================================================

def calculate_room_distance(room1, room2):

    center1_x = (
        room1["x"] + room1["width"] / 2
    )

    center1_y = (
        room1["y"] + room1["height"] / 2
    )

    center2_x = (
        room2["x"] + room2["width"] / 2
    )

    center2_y = (
        room2["y"] + room2["height"] / 2
    )

    distance = math.sqrt(

        (center2_x - center1_x) ** 2 +

        (center2_y - center1_y) ** 2

    )

    return distance


# ==========================================================
# 3. CHECK ROOM OVERLAPS
# ==========================================================

def check_overlaps(layout):

    overlaps = []

    for i in range(len(layout)):

        for j in range(i + 1, len(layout)):

            room1 = layout[i]

            room2 = layout[j]

            overlap_x = (

                room1["x"] <
                room2["x"] + room2["width"]

                and

                room1["x"] + room1["width"] >
                room2["x"]

            )

            overlap_y = (

                room1["y"] <
                room2["y"] + room2["height"]

                and

                room1["y"] + room1["height"] >
                room2["y"]

            )

            if overlap_x and overlap_y:

                overlaps.append(
                    (room1["name"], room2["name"])
                )

    return overlaps


# ==========================================================
# 4. EVALUATE LAYOUT QUALITY
# ==========================================================

def evaluate_layout(layout):

    score = 0

    if not layout:
        return float("inf")

    # Identify room categories
    living_rooms = [
        room for room in layout
        if room["type"] == "Living Room"
    ]

    kitchens = [
        room for room in layout
        if room["type"] == "Kitchen"
    ]

    bedrooms = [
        room for room in layout
        if room["type"] == "Bedroom"
    ]

    bathrooms = [
        room for room in layout
        if room["type"] == "Bathroom"
    ]

    parking_rooms = [
        room for room in layout
        if room["type"] == "Parking"
    ]

    # Living Room near Kitchen
    for living in living_rooms:

        for kitchen in kitchens:

            score += (
                calculate_room_distance(
                    living,
                    kitchen
                ) * 2
            )

    # Bedroom near Bathroom
    for bedroom in bedrooms:

        if bathrooms:

            nearest_distance = min(

                calculate_room_distance(
                    bedroom,
                    bathroom
                )

                for bathroom in bathrooms

            )

            score += nearest_distance * 2

    # Parking near Living Room
    for parking in parking_rooms:

        for living in living_rooms:

            score += calculate_room_distance(
                parking,
                living
            )

    # Penalize overlapping rooms
    overlaps = check_overlaps(layout)

    score += len(overlaps) * 10000

    return score


# ==========================================================
# 5. GENERATE DIFFERENT ROOM ARRANGEMENTS
# ==========================================================

def generate_arrangements(rooms):

    arrangements = []

    # Arrangement 1: Priority order
    arrangements.append(
        rooms.copy()
    )

    # Arrangement 2: Reverse order
    arrangements.append(
        list(reversed(rooms))
    )

    # Arrangement 3: Larger rooms first
    arrangements.append(
        sorted(
            rooms,
            key=lambda room: room["weight"],
            reverse=True
        )
    )

    # Arrangement 4: Smaller rooms first
    arrangements.append(
        sorted(
            rooms,
            key=lambda room: room["weight"]
        )
    )

    # Arrangement 5: Living room and kitchen first
    living_kitchen = [
        room for room in rooms
        if room["type"] in [
            "Living Room",
            "Kitchen"
        ]
    ]

    remaining_rooms = [
        room for room in rooms
        if room["type"] not in [
            "Living Room",
            "Kitchen"
        ]
    ]

    arrangements.append(
        living_kitchen + remaining_rooms
    )

    # Arrangement 6: Bedrooms and bathrooms together
    bedroom_bathroom = [
        room for room in rooms
        if room["type"] in [
            "Bedroom",
            "Bathroom"
        ]
    ]

    other_rooms = [
        room for room in rooms
        if room["type"] not in [
            "Bedroom",
            "Bathroom"
        ]
    ]

    arrangements.append(
        other_rooms + bedroom_bathroom
    )

    return arrangements


# ==========================================================
# 6. AUTOMATIC ROOM OPTIMIZATION
# ==========================================================

def optimize_room_layout(
    rooms,
    length,
    width,
    columns,
    space_factor=0.92
):

    arrangements = generate_arrangements(rooms)

    best_layout = None

    best_score = float("inf")

    for arrangement in arrangements:

        candidate_layout = build_layout(

            arrangement,

            length,

            width,

            columns,

            space_factor

        )

        candidate_score = evaluate_layout(
            candidate_layout
        )

        if candidate_score < best_score:

            best_score = candidate_score

            best_layout = candidate_layout

    return best_layout


# ==========================================================
# 7. MAIN SMART LAYOUT GENERATOR
# ==========================================================

def generate_smart_layout(

    length,

    width,

    bedrooms,

    bathrooms,

    kitchen=1,

    living_room=1,

    parking="No",

    layout_style="Modern Layout"

):

    # ------------------------------------------------------
    # INPUT VALIDATION
    # ------------------------------------------------------

    if length <= 0 or width <= 0:

        raise ValueError(
            "Plot dimensions must be greater than zero."
        )

    counts = [
        bedrooms,
        bathrooms,
        kitchen,
        living_room
    ]

    for count in counts:

        if not isinstance(count, int) or count < 0:

            raise ValueError(
                "Room counts must be non-negative integers."
            )

    if parking not in ["Yes", "No"]:

        raise ValueError(
            "Parking must be Yes or No."
        )

    # ------------------------------------------------------
    # CREATE ROOM REQUIREMENTS
    # ------------------------------------------------------

    rooms = []

    if parking == "Yes":

        rooms.append({

            "name": "Parking",

            "type": "Parking",

            "weight": 1.2

        })

    if living_room > 0:

        rooms.append({

            "name": "Living Room",

            "type": "Living Room",

            "weight": 1.6

        })

    if kitchen > 0:

        rooms.append({

            "name": "Kitchen",

            "type": "Kitchen",

            "weight": 1.0

        })

    for i in range(bedrooms):

        rooms.append({

            "name": f"Bedroom {i + 1}",

            "type": "Bedroom",

            "weight": 1.3

        })

    for i in range(bathrooms):

        rooms.append({

            "name": f"Bathroom {i + 1}",

            "type": "Bathroom",

            "weight": 0.7

        })

    if not rooms:

        return []

    # ------------------------------------------------------
    # ROOM PRIORITY
    # ------------------------------------------------------

    priority = {

        "Parking": 0,

        "Living Room": 1,

        "Kitchen": 2,

        "Bedroom": 3,

        "Bathroom": 4

    }

    rooms.sort(

        key=lambda room: priority.get(
            room["type"],
            5
        )

    )

    # ------------------------------------------------------
    # LAYOUT STYLE SETTINGS
    # ------------------------------------------------------

    if layout_style == "Compact Layout":

        columns = 3

        space_factor = 0.90

    elif layout_style == "Spacious Layout":

        columns = 2

        space_factor = 0.92

    else:

        columns = 2

        space_factor = 0.92

    # ------------------------------------------------------
    # OPTIMIZE LAYOUT
    # ------------------------------------------------------

    optimized_layout = optimize_room_layout(

        rooms,

        length,

        width,

        columns,

        space_factor

    )

    # ------------------------------------------------------
    # FINAL VALIDATION
    # ------------------------------------------------------

    if optimized_layout is None:

        raise ValueError(
            "Unable to generate a suitable room layout."
        )

    overlaps = check_overlaps(
        optimized_layout
    )

    if overlaps:

        raise ValueError(
            "Generated layout contains overlapping rooms."
        )

    return optimized_layout