import plotly.graph_objects as go

from smart_layout import generate_smart_layout


def generate_3d_floor_plan(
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

    # ==========================================
    # GET ROOM LAYOUT
    # ==========================================

    if custom_layout is not None:
        rooms = custom_layout

    else:
        rooms = generate_smart_layout(
            length,
            width,
            bedrooms,
            bathrooms,
            kitchen,
            living_room,
            parking,
            layout_style
        )

    # ==========================================
    # ROOM COLORS
    # ==========================================

    colors = {
        "Bedroom": "#60A5FA",
        "Bathroom": "#A78BFA",
        "Kitchen": "#FBBF24",
        "Living Room": "#34D399",
        "Parking": "#94A3B8"
    }

    fig = go.Figure()

    wall_height = 3

    # ==========================================
    # DRAW EACH ROOM
    # ==========================================

    for room in rooms:

        room_name = room["name"]

        x1 = room["x"]
        y1 = room["y"]

        x2 = x1 + room["width"]
        y2 = y1 + room["height"]

        # Identify room type
        if "Bedroom" in room_name:
            room_type = "Bedroom"

        elif "Bathroom" in room_name:
            room_type = "Bathroom"

        elif "Kitchen" in room_name:
            room_type = "Kitchen"

        elif "Living Room" in room_name:
            room_type = "Living Room"

        elif "Parking" in room_name:
            room_type = "Parking"

        else:
            room_type = "Bedroom"

        color = colors.get(room_type, "#CBD5E1")

        # ======================================
        # ROOM FLOOR
        # ======================================

        fig.add_trace(go.Mesh3d(
            x=[x1, x2, x2, x1],
            y=[y1, y1, y2, y2],
            z=[0, 0, 0, 0],

            i=[0, 0],
            j=[1, 2],
            k=[2, 3],

            color=color,
            opacity=0.95,
            name=room_name,
            showlegend=False
        ))

        # ======================================
        # ROOM WALLS
        # ======================================

        wall_positions = [
            (x1, y1, x2, y1),
            (x2, y1, x2, y2),
            (x2, y2, x1, y2),
            (x1, y2, x1, y1)
        ]

        for wx1, wy1, wx2, wy2 in wall_positions:

            fig.add_trace(go.Mesh3d(
                x=[wx1, wx2, wx2, wx1],
                y=[wy1, wy2, wy2, wy1],
                z=[
                    0,
                    0,
                    wall_height,
                    wall_height
                ],

                i=[0, 0],
                j=[1, 2],
                k=[2, 3],

                color="#64748B",
                opacity=0.35,
                flatshading=True,
                showlegend=False,
                hoverinfo="skip"
            ))

        # ======================================
        # ROOM LABELS
        # ======================================

        center_x = (x1 + x2) / 2
        center_y = (y1 + y2) / 2

        fig.add_trace(go.Scatter3d(
            x=[center_x],
            y=[center_y],
            z=[0.2],

            mode="text",

            text=[room_name],

            textfont=dict(
                size=12,
                color="#111827"
            ),

            showlegend=False
        ))

    # ==========================================
    # OUTER PLOT BOUNDARY
    # ==========================================

    boundary_x = [0, length, length, 0, 0]
    boundary_y = [0, 0, width, width, 0]
    boundary_z = [0, 0, 0, 0, 0]

    fig.add_trace(go.Scatter3d(
        x=boundary_x,
        y=boundary_y,
        z=boundary_z,

        mode="lines",

        line=dict(
            color="#0F172A",
            width=6
        ),

        name="Plot Boundary",
        showlegend=False
    ))

    # ==========================================
    # 3D LAYOUT SETTINGS
    # ==========================================

    fig.update_layout(
        title={
            "text": "ArchAI - 3D Floor Plan Visualization",
            "x": 0.5
        },

        scene=dict(
            xaxis_title="Length (Feet)",
            yaxis_title="Width (Feet)",
            zaxis_title="Wall Height",

            xaxis=dict(range=[0, length]),
            yaxis=dict(range=[0, width]),
            zaxis=dict(range=[0, wall_height + 1]),

            aspectmode="data",

            bgcolor="#F8FAFC"
        ),

        height=700,

        margin=dict(
            l=0,
            r=0,
            t=60,
            b=0
        )
    )

    return fig