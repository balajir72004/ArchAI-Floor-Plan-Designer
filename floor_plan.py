import matplotlib.pyplot as plt
import matplotlib.patches as patches

from smart_layout import generate_smart_layout


# ==================================================
# DRAW DOOR
# ==================================================

def draw_door(ax, x, y, room_width, room_height):

    door_width = min(
        2.5,
        room_width * 0.25,
        room_height * 0.25
    )

    if door_width <= 0:
        return

    hinge_x = x + min(1.0, room_width * 0.15) + door_width

    # Door leaf
    ax.plot(
        [hinge_x, hinge_x],
        [y, y + door_width],
        color="#78350f",
        linewidth=2
    )

    # Door opening arc
    arc = patches.Arc(
        (hinge_x, y),
        door_width * 2,
        door_width * 2,
        theta1=0,
        theta2=90,
        color="#92400e",
        linewidth=1.5
    )

    ax.add_patch(arc)


# ==================================================
# DRAW WINDOW
# ==================================================

def draw_window(ax, x, y, room_width, room_height):

    window_width = room_width * 0.3

    window_start = x + room_width * 0.35
    window_end = window_start + window_width

    window_y = y + room_height

    # Window opening
    ax.plot(
        [window_start, window_end],
        [window_y, window_y],
        color="white",
        linewidth=7,
        solid_capstyle="butt"
    )

    # Window frame
    ax.plot(
        [window_start, window_end],
        [window_y - 0.08, window_y - 0.08],
        color="#0284c7",
        linewidth=2
    )

    ax.plot(
        [window_start, window_end],
        [window_y + 0.08, window_y + 0.08],
        color="#0284c7",
        linewidth=2
    )


# ==================================================
# BEDROOM FURNITURE
# ==================================================

def draw_bedroom(ax, x, y, w, h):

    bed_x = x + w * 0.25
    bed_y = y + h * 0.25

    bed_w = w * 0.5
    bed_h = h * 0.4

    # Bed frame
    ax.add_patch(
        patches.Rectangle(
            (bed_x, bed_y),
            bed_w,
            bed_h,
            facecolor="#93c5fd",
            edgecolor="#1d4ed8",
            linewidth=1.5
        )
    )

    # Pillow 1
    ax.add_patch(
        patches.Rectangle(
            (
                bed_x + bed_w * 0.12,
                bed_y + bed_h * 0.7
            ),
            bed_w * 0.3,
            bed_h * 0.2,
            facecolor="white",
            edgecolor="#1d4ed8"
        )
    )

    # Pillow 2
    ax.add_patch(
        patches.Rectangle(
            (
                bed_x + bed_w * 0.58,
                bed_y + bed_h * 0.7
            ),
            bed_w * 0.3,
            bed_h * 0.2,
            facecolor="white",
            edgecolor="#1d4ed8"
        )
    )

    # Bed label
    ax.text(
        bed_x + bed_w / 2,
        bed_y + bed_h * 0.4,
        "BED",
        ha="center",
        va="center",
        fontsize=8,
        fontweight="bold"
    )

    # Side table
    table_size = min(w, h) * 0.12

    ax.add_patch(
        patches.Rectangle(
            (
                x + w * 0.08,
                y + h * 0.3
            ),
            table_size,
            table_size,
            facecolor="#fcd34d",
            edgecolor="#92400e"
        )
    )


# ==================================================
# LIVING ROOM FURNITURE
# ==================================================

def draw_living_room(ax, x, y, w, h):

    sofa_x = x + w * 0.15
    sofa_y = y + h * 0.55

    sofa_w = w * 0.7
    sofa_h = h * 0.18

    # Sofa
    ax.add_patch(
        patches.FancyBboxPatch(
            (sofa_x, sofa_y),
            sofa_w,
            sofa_h,
            boxstyle="round,pad=0.05",
            facecolor="#86efac",
            edgecolor="#15803d",
            linewidth=1.5
        )
    )

    ax.text(
        sofa_x + sofa_w / 2,
        sofa_y + sofa_h / 2,
        "SOFA",
        ha="center",
        va="center",
        fontsize=8,
        fontweight="bold"
    )

    # Centre table
    table_w = w * 0.35
    table_h = h * 0.12

    ax.add_patch(
        patches.Rectangle(
            (
                x + w * 0.325,
                y + h * 0.25
            ),
            table_w,
            table_h,
            facecolor="#d6a56d",
            edgecolor="#78350f"
        )
    )

    ax.text(
        x + w / 2,
        y + h * 0.31,
        "TABLE",
        ha="center",
        fontsize=7
    )


# ==================================================
# KITCHEN FURNITURE
# ==================================================

def draw_kitchen(ax, x, y, w, h):

    counter_x = x + w * 0.15
    counter_y = y + h * 0.25

    counter_w = w * 0.7
    counter_h = h * 0.2

    # Kitchen counter
    ax.add_patch(
        patches.Rectangle(
            (counter_x, counter_y),
            counter_w,
            counter_h,
            facecolor="#fde68a",
            edgecolor="#b45309",
            linewidth=1.5
        )
    )

    # Sink
    ax.add_patch(
        patches.Rectangle(
            (
                counter_x + counter_w * 0.1,
                counter_y + counter_h * 0.2
            ),
            counter_w * 0.3,
            counter_h * 0.6,
            facecolor="#bae6fd",
            edgecolor="#0369a1"
        )
    )

    # Stove
    stove_x = counter_x + counter_w * 0.65

    ax.add_patch(
        patches.Rectangle(
            (
                stove_x,
                counter_y + counter_h * 0.2
            ),
            counter_w * 0.25,
            counter_h * 0.6,
            facecolor="#64748b",
            edgecolor="#334155"
        )
    )

    ax.text(
        x + w / 2,
        y + h * 0.12,
        "KITCHEN",
        ha="center",
        fontsize=8,
        fontweight="bold"
    )


# ==================================================
# BATHROOM FIXTURES
# ==================================================

def draw_bathroom(ax, x, y, w, h):

    fixture_size = min(w, h) * 0.16

    # Washbasin
    ax.add_patch(
        patches.Ellipse(
            (x + w * 0.25, y + h * 0.3),
            fixture_size * 1.5,
            fixture_size,
            facecolor="#bae6fd",
            edgecolor="#0369a1"
        )
    )

    # Toilet
    ax.add_patch(
        patches.Ellipse(
            (x + w * 0.7, y + h * 0.3),
            fixture_size * 1.2,
            fixture_size * 1.5,
            facecolor="white",
            edgecolor="#475569"
        )
    )

    # Shower area
    ax.add_patch(
        patches.Rectangle(
            (
                x + w * 0.35,
                y + h * 0.6
            ),
            w * 0.3,
            h * 0.2,
            facecolor="#e0f2fe",
            edgecolor="#0284c7",
            linestyle="--"
        )
    )

    ax.text(
        x + w / 2,
        y + h * 0.7,
        "SHOWER",
        ha="center",
        fontsize=6
    )


# ==================================================
# PARKING
# ==================================================

def draw_parking(ax, x, y, w, h):

    car_w = w * 0.45
    car_h = h * 0.65

    car_x = x + (w - car_w) / 2
    car_y = y + (h - car_h) / 2

    # Car body
    ax.add_patch(
        patches.FancyBboxPatch(
            (car_x, car_y),
            car_w,
            car_h,
            boxstyle="round,pad=0.1",
            facecolor="#cbd5e1",
            edgecolor="#334155",
            linewidth=1.5
        )
    )

    ax.text(
        x + w / 2,
        y + h * 0.1,
        "CAR PARKING",
        ha="center",
        fontsize=8,
        fontweight="bold"
    )


# ==================================================
# DRAW ROOM
# ==================================================

def draw_room(ax, room, colors):

    name = room["name"]
    room_type = room["type"]

    x = room["x"]
    y = room["y"]

    w = room["width"]
    h = room["height"]

    color = colors.get(room_type, "#f1f5f9")

    # Room boundary
    ax.add_patch(
        patches.Rectangle(
            (x, y),
            w,
            h,
            linewidth=2,
            edgecolor="#334155",
            facecolor=color
        )
    )

    # Room name
    ax.text(
        x + w / 2,
        y + h * 0.9,
        name,
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color="#172554"
    )

    # Door and window
    draw_door(ax, x, y, w, h)
    draw_window(ax, x, y, w, h)

    # Furniture
    furniture_functions = {
        "Bedroom": draw_bedroom,
        "Living Room": draw_living_room,
        "Kitchen": draw_kitchen,
        "Bathroom": draw_bathroom,
        "Parking": draw_parking
    }

    furniture_function = furniture_functions.get(room_type)

    if furniture_function:
        furniture_function(ax, x, y, w, h)

    # Room dimensions
    ax.text(
        x + w / 2,
        y + h * 0.04,
        f"{w:.1f} x {h:.1f} ft",
        ha="center",
        fontsize=7,
        color="#475569"
    )


# ==================================================
# MAIN FLOOR PLAN GENERATOR
# ==================================================

def generate_floor_plan(
    length,
    width,
    bedrooms,
    bathrooms,
    kitchen=1,
    living_room=1,
    parking="No",
    layout_style="Modern Layout",
    custom_layout=None
):

    # Generate or use customized layout
    if custom_layout is not None:

        layout = custom_layout

    else:

        layout = generate_smart_layout(
            length=length,
            width=width,
            bedrooms=bedrooms,
            bathrooms=bathrooms,
            kitchen=kitchen,
            living_room=living_room,
            parking=parking,
            layout_style=layout_style
        )

    # Room colours
    colors = {
        "Bedroom": "#dbeafe",
        "Bathroom": "#e0e7ff",
        "Kitchen": "#fef3c7",
        "Living Room": "#dcfce7",
        "Parking": "#e5e7eb"
    }

    # Create figure
    fig, ax = plt.subplots(figsize=(12, 12))

    fig.patch.set_facecolor("#f8fafc")
    ax.set_facecolor("#f8fafc")

    # Outer boundary
    outer = patches.Rectangle(
        (0, 0),
        length,
        width,
        linewidth=5,
        edgecolor="#172554",
        facecolor="white"
    )

    ax.add_patch(outer)

    # Draw all rooms
    for room in layout:

        draw_room(ax, room, colors)

    # Plot settings
    ax.set_xlim(-1, length + 1)
    ax.set_ylim(-1, width + 1)

    ax.set_aspect("equal")

    ax.set_title(
        "ArchAI | Professional Smart Floor Plan",
        fontsize=18,
        fontweight="bold",
        color="#172554",
        pad=20
    )

    ax.set_xlabel(
        "Length (Feet)",
        fontsize=11
    )

    ax.set_ylabel(
        "Width (Feet)",
        fontsize=11
    )

    ax.grid(False)

    plt.tight_layout()

    return fig