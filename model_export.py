import trimesh


def generate_3d_model(
    length,
    width,
    bedrooms,
    bathrooms,
    kitchen=1,
    living_room=1,
    parking="No",
    custom_layout=None
):

    model = trimesh.Scene()

    # =====================================
    # CONFIGURATION
    # =====================================

    wall_height = 10
    wall_thickness = 0.3
    floor_thickness = 0.2

    room_colors = {
        "Bedroom": [100, 149, 237, 255],
        "Bathroom": [64, 224, 208, 255],
        "Kitchen": [255, 165, 0, 255],
        "Living Room": [144, 238, 144, 255],
        "Parking": [169, 169, 169, 255]
    }

    wall_color = [220, 220, 220, 255]

    # =====================================
    # FLOOR
    # =====================================

    floor = trimesh.creation.box(
        extents=[length, width, floor_thickness]
    )

    floor.apply_translation([
        length / 2,
        width / 2,
        -floor_thickness / 2
    ])

    floor.visual.face_colors = [180, 180, 180, 255]

    model.add_geometry(
        floor,
        node_name="Building Floor"
    )

    # =====================================
    # WALL FUNCTION
    # =====================================

    def create_wall(name, size, position):

        wall = trimesh.creation.box(
            extents=size
        )

        wall.apply_translation(position)

        wall.visual.face_colors = wall_color

        model.add_geometry(
            wall,
            node_name=name
        )

    # =====================================
    # OUTER WALLS
    # =====================================

    create_wall(
        "Front Wall",
        [length, wall_thickness, wall_height],
        [length / 2, 0, wall_height / 2]
    )

    create_wall(
        "Back Wall",
        [length, wall_thickness, wall_height],
        [length / 2, width, wall_height / 2]
    )

    create_wall(
        "Left Wall",
        [wall_thickness, width, wall_height],
        [0, width / 2, wall_height / 2]
    )

    create_wall(
        "Right Wall",
        [wall_thickness, width, wall_height],
        [length, width / 2, wall_height / 2]
    )

    # =====================================
    # GET ROOM LAYOUT
    # =====================================

    if custom_layout is None:

        from smart_layout import generate_smart_layout

        custom_layout = generate_smart_layout(
            length,
            width,
            bedrooms,
            bathrooms,
            kitchen,
            living_room,
            parking
        )

    # =====================================
    # CREATE INDIVIDUAL ROOMS
    # =====================================

    for room in custom_layout:

        x = room["x"]
        y = room["y"]

        room_width = room["width"]
        room_height = room["height"]

        room_name = room["name"]
        room_type = room["type"]

        if room_width <= 0 or room_height <= 0:
            continue

        # Room floor

        room_floor = trimesh.creation.box(
            extents=[
                room_width,
                room_height,
                0.08
            ]
        )

        room_floor.apply_translation([
            x + room_width / 2,
            y + room_height / 2,
            0.05
        ])

        room_floor.visual.face_colors = room_colors.get(
            room_type,
            [200, 200, 200, 255]
        )

        model.add_geometry(
            room_floor,
            node_name=room_name + " Floor"
        )

        # Room label

        label = trimesh.creation.box(
            extents=[
                min(room_width * 0.2, 1),
                min(room_height * 0.2, 1),
                0.05
            ]
        )

        label.apply_translation([
            x + room_width / 2,
            y + room_height / 2,
            0.15
        ])

        label.visual.face_colors = [255, 255, 255, 255]

        model.add_geometry(
            label,
            node_name=room_name + " Label Marker"
        )

    # =====================================
    # INTERNAL PARTITIONS
    # =====================================

    # Draw shared room boundaries only once.

    edges = {}

    tolerance = 0.001

    for room in custom_layout:

        x1 = room["x"]
        y1 = room["y"]

        x2 = x1 + room["width"]
        y2 = y1 + room["height"]

        # Vertical boundaries

        for x in [x1, x2]:

            key = ("V", round(x, 3))

            edges.setdefault(key, []).append(
                (y1, y2)
            )

        # Horizontal boundaries

        for y in [y1, y2]:

            key = ("H", round(y, 3))

            edges.setdefault(key, []).append(
                (x1, x2)
            )

    # =====================================
    # DRAW WALL SEGMENTS
    # =====================================

    for (direction, coordinate), segments in edges.items():

        # Merge touching segments

        segments.sort()

        merged = []

        for start, end in segments:

            if merged and start <= merged[-1][1] + tolerance:

                merged[-1] = (
                    merged[-1][0],
                    max(merged[-1][1], end)
                )

            else:

                merged.append((start, end))

        for index, (start, end) in enumerate(merged):

            if end - start <= tolerance:
                continue

            if direction == "V":

                create_wall(
                    f"Vertical Partition {coordinate}_{index}",
                    [
                        wall_thickness,
                        end - start,
                        wall_height
                    ],
                    [
                        coordinate,
                        (start + end) / 2,
                        wall_height / 2
                    ]
                )

            else:

                create_wall(
                    f"Horizontal Partition {coordinate}_{index}",
                    [
                        end - start,
                        wall_thickness,
                        wall_height
                    ],
                    [
                        (start + end) / 2,
                        coordinate,
                        wall_height / 2
                    ]
                )

    return model