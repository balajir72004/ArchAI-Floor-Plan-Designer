import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
import io

from database import (
    create_database,
    save_design,
    get_designs,
    delete_design
)

from floor_plan import generate_floor_plan
from smart_layout import generate_smart_layout
from room_adjacency import analyze_room_adjacency
from room_validation import validate_room_dimensions
from floor_plan_3d import generate_3d_floor_plan
from model_export import generate_3d_model
from pdf_generator import generate_pdf


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="ArchAI | Smart Floor Plan Designer",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# DATABASE
# ============================================================

create_database()


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #eef2ff, #f8fafc);
}

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #172554, #1e3a8a);
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #172554;
}

.subtitle {
    color: #64748b;
    font-size: 15px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 23px;
    font-weight: 700;
    color: #1e3a8a;
    margin-top: 15px;
    margin-bottom: 15px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border-left: 5px solid #2563eb;
    box-shadow: 0px 5px 18px rgba(0,0,0,0.06);
}

.metric-label {
    color: #64748b;
    font-size: 14px;
}

.metric-value {
    color: #172554;
    font-size: 25px;
    font-weight: 800;
}

.info-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 5px 18px rgba(0,0,0,0.06);
    margin-bottom: 15px;
}

.stButton > button {
    border-radius: 10px;
    border: none;
    background: linear-gradient(90deg, #2563eb, #7c3aed);
    color: white;
    font-weight: 600;
    padding: 10px 20px;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #1d4ed8, #6d28d9);
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "custom_layout" not in st.session_state:
    st.session_state.custom_layout = None

if "original_layout" not in st.session_state:
    st.session_state.original_layout = None

if "current_design" not in st.session_state:
    st.session_state.current_design = None

if "design_generated" not in st.session_state:
    st.session_state.design_generated = False

if "fig_3d" not in st.session_state:
    st.session_state.fig_3d = None

if "glb_data" not in st.session_state:
    st.session_state.glb_data = None


# ============================================================
# HELPER FUNCTION
# ============================================================

def metric_card(label, value):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# SIDEBAR - PROFESSIONAL NAVIGATION
# ============================================================

with st.sidebar:

    st.markdown("""
        <div style="text-align:center; padding:15px 5px;">
            <h1 style="font-size:38px; margin-bottom:0;">
                🏠 ArchAI
            </h1>
            <p style="font-size:13px; color:#cbd5e1;">
                SMART ARCHITECTURAL DESIGNER
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 🧭 MAIN MENU")

    page = st.radio(
        "Navigate",
        [
            "Dashboard",
            "Create Floor Plan",
            "My Designs",
            "About Project"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("### ✨ SYSTEM FEATURES")

    st.markdown("""
        <div style="
            background:rgba(255,255,255,0.10);
            padding:15px;
            border-radius:12px;
            line-height:2.2;
        ">
            📐 Smart Layout Generation<br>
            ✏️ Interactive Room Editor<br>
            🔍 Room Validation<br>
            🏠 2D Visualization<br>
            🏗️ 3D Visualization<br>
            📦 GLB Model Export<br>
            📄 PDF & PNG Export
        </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
        <div style="text-align:center; padding:10px;">
            <p style="font-size:12px; color:#cbd5e1;">
                Version 1.0<br>
                Built with Python & Streamlit
            </p>
        </div>
    """, unsafe_allow_html=True)

# ============================================================
# DASHBOARD - PROFESSIONAL UI
# ============================================================

if page == "Dashboard":

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #172554, #2563eb, #7c3aed);
            padding: 40px;
            border-radius: 20px;
            color: white;
            margin-bottom: 25px;
        ">
            <h1 style="font-size: 38px; margin-bottom: 8px;">
                🏠 Welcome to ArchAI
            </h1>
            <h3 style="font-weight: 400;">
                Smart Architectural Floor Plan Designer
            </h3>
            <p style="font-size: 16px;">
                Design, customize and visualize your dream house
                using intelligent layout generation.
            </p>
        </div>
    """, unsafe_allow_html=True)

    designs = get_designs()

    total_designs = len(designs)

    total_bedrooms = sum(
        design[4] for design in designs
    ) if designs else 0

    total_bathrooms = sum(
        design[5] for design in designs
    ) if designs else 0

    total_area = sum(
        design[2] * design[3] for design in designs
    ) if designs else 0

    # DASHBOARD METRICS

    st.markdown("## 📊 Dashboard Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card("🏠 Total Designs", total_designs)

    with col2:
        metric_card("🛏️ Total Bedrooms", total_bedrooms)

    with col3:
        metric_card("🚿 Total Bathrooms", total_bathrooms)

    with col4:
        metric_card("📐 Total Plot Area", f"{total_area:.0f} m²")

    st.markdown("---")

    # QUICK ACTIONS

    st.markdown("## 🚀 Quick Actions")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
            <div class="info-card">
                <h2>📐 Create Floor Plan</h2>
                <p>
                    Generate customized house layouts
                    using plot dimensions and room requirements.
                </p>
            </div>
        """, unsafe_allow_html=True)

        if st.button(
            "➕ Start Designing",
            use_container_width=True
        ):
            st.session_state.design_generated = False
            st.session_state.custom_layout = None
            st.session_state.original_layout = None
            st.session_state.current_design = None
            st.rerun()

    with col2:

        st.markdown("""
            <div class="info-card">
                <h2>💾 My Designs</h2>
                <p>
                    View and manage your previously
                    saved architectural floor plans.
                </p>
            </div>
        """, unsafe_allow_html=True)

        if st.button(
            "📂 View Saved Designs",
            use_container_width=True
        ):
            st.info("Select My Designs from the sidebar.")

    st.markdown("---")

    # FEATURES

    st.markdown("## ✨ ArchAI Features")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
            <div class="info-card">
                <h3>🧠 Smart Layout</h3>
                <p>Generate room arrangements using
                rule-based layout optimization.</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="info-card">
                <h3>✏️ Room Editor</h3>
                <p>Customize room dimensions
                and positions interactively.</p>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class="info-card">
                <h3>🏗️ 3D Visualization</h3>
                <p>Explore your floor plan
                through a 3D representation.</p>
            </div>
        """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
            <div class="info-card">
                <h3>🔍 Room Validation</h3>
                <p>Check room dimensions,
                boundaries and overlapping.</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class="info-card">
                <h3>📄 PDF & PNG Export</h3>
                <p>Download your generated
                architectural floor plans.</p>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class="info-card">
                <h3>📦 GLB Export</h3>
                <p>Export customized 3D models
                for external viewing.</p>
            </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # RECENT DESIGNS

    st.markdown("## 🕒 Recent Designs")

    if designs:

        recent_designs = designs[:5]

        recent_data = []

        for design in recent_designs:

            recent_data.append({
                "Design Name": design[1],
                "Length (m)": design[2],
                "Width (m)": design[3],
                "Bedrooms": design[4],
                "Bathrooms": design[5],
                "Created At": design[10]
            })

        recent_df = pd.DataFrame(recent_data)

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No saved designs yet. Create your first floor plan!"
        )

    st.markdown("---")

    st.success(
        "ArchAI System Status: Active 🟢"
    )

# ============================================================
# CREATE FLOOR PLAN
# ============================================================

elif page == "Create Floor Plan":

    st.markdown(
        '<div class="main-title">📐 Create Your Floor Plan</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Design your dream house with ArchAI.</div>',
        unsafe_allow_html=True
    )

        # --------------------------------------------------------
    # PLOT INFORMATION
    # --------------------------------------------------------

    st.markdown("## 🏡 Plot Information")

    st.markdown("""
        <div class="info-card">
            <h4>📐 Enter Your Plot Dimensions</h4>
            <p>Specify the length and width of your building plot.</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        length = st.number_input(
            "📏 Plot Length (meters)",
            min_value=5.0,
            max_value=100.0,
            value=20.0,
            step=1.0,
            key="plot_length"
        )

    with col2:
        width = st.number_input(
            "📐 Plot Width (meters)",
            min_value=5.0,
            max_value=100.0,
            value=15.0,
            step=1.0,
            key="plot_width"
        )

    plot_area = length * width

    st.success(f"📊 Total Plot Area: {plot_area:.2f} m²")

    st.markdown("---")

    # --------------------------------------------------------
    # ROOM REQUIREMENTS
    # --------------------------------------------------------

    st.markdown("## 🛏️ Room Requirements")

    st.markdown("""
        <div class="info-card">
            <h4>🏠 Customize Your House</h4>
            <p>Select the number of rooms required for your house.</p>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:

        bedrooms = st.number_input(
            "🛏️ Number of Bedrooms",
            min_value=1,
            max_value=10,
            value=2,
            key="bedroom_count"
        )

        bathrooms = st.number_input(
            "🚿 Number of Bathrooms",
            min_value=1,
            max_value=10,
            value=2,
            key="bathroom_count"
        )

    with col2:

        kitchen = st.number_input(
            "🍳 Number of Kitchens",
            min_value=0,
            max_value=3,
            value=1,
            key="kitchen_count"
        )

        living_room = st.number_input(
            "🛋️ Number of Living Rooms",
            min_value=0,
            max_value=3,
            value=1,
            key="living_count"
        )

    st.markdown("---")

    # --------------------------------------------------------
    # DESIGN PREFERENCES
    # --------------------------------------------------------

    st.markdown("## 🎨 Design Preferences")

    col1, col2 = st.columns(2)

    with col1:

        parking = st.selectbox(
            "🚗 Parking Facility",
            ["No", "Yes"],
            key="parking_option"
        )

    with col2:

        layout_style = st.selectbox(
            "🏡 Layout Style",
            [
                "Modern Layout",
                "Compact Layout",
                "Spacious Layout"
            ],
            key="layout_option"
        )

    design_name = st.text_input(
        "✏️ Design Name",
        value="",
        placeholder="Example: My Dream House",
        key="design_name_input"
    )

    st.markdown("---")
    # --------------------------------------------------------
    # GENERATE FLOOR PLAN
    # --------------------------------------------------------

    if st.button(
        "✨ Generate Smart Floor Plan",
        use_container_width=True
    ):

        try:

            original = generate_smart_layout(
                length,
                width,
                bedrooms,
                bathrooms,
                kitchen,
                living_room,
                parking,
                layout_style
            )

            if not original:

                st.error("Unable to generate rooms. Check your requirements.")

            else:

                st.session_state.current_design = {
                    "design_name": design_name.strip() or "Untitled Design",
                    "length": length,
                    "width": width,
                    "bedrooms": bedrooms,
                    "bathrooms": bathrooms,
                    "kitchen": kitchen,
                    "living_room": living_room,
                    "parking": parking,
                    "layout_style": layout_style
                }

                st.session_state.original_layout = [
                    room.copy() for room in original
                ]

                st.session_state.custom_layout = [
                    room.copy() for room in original
                ]

                st.session_state.design_generated = True

                st.session_state.fig_3d = None
                st.session_state.glb_data = None

                st.success("Floor plan generated successfully!")

        except Exception as e:

            st.error(f"Floor plan generation failed: {e}")

    # ========================================================
    # DISPLAY GENERATED DESIGN
    # ========================================================

    if st.session_state.design_generated:

        design = st.session_state.current_design

        custom_layout = st.session_state.custom_layout or []

        # ----------------------------------------------------
        # DESIGN SUMMARY
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">📊 Design Summary</div>',
            unsafe_allow_html=True
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            metric_card("Bedrooms", design["bedrooms"])

        with col2:
            metric_card("Bathrooms", design["bathrooms"])

        with col3:
            metric_card("Kitchen", design["kitchen"])

        with col4:
            metric_card("Living Rooms", design["living_room"])

        # ----------------------------------------------------
        # INTERACTIVE ROOM EDITOR
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">✏️ Interactive Room Editor</div>',
            unsafe_allow_html=True
        )

        if custom_layout:

            st.info(
                "Select a room to change its dimensions and position."
            )

            room_names = [
                room["name"] for room in custom_layout
            ]

            selected_room_name = st.selectbox(
                "🏠 Select Room",
                room_names,
                key="selected_room"
            )

            selected_index = room_names.index(
                selected_room_name
            )

            selected_room = custom_layout[selected_index]

            st.markdown("### 📐 Room Dimensions")

            col1, col2 = st.columns(2)

            with col1:

                new_width = st.number_input(
                    "Room Width (meters)",
                    min_value=0.5,
                    max_value=float(design["length"]),
                    value=float(selected_room["width"]),
                    step=0.5,
                    key=f"edit_width_{selected_index}"
                )

                new_x = st.number_input(
                    "Horizontal Position (X)",
                    min_value=0.0,
                    max_value=float(design["length"]),
                    value=float(selected_room["x"]),
                    step=0.5,
                    key=f"edit_x_{selected_index}"
                )

            with col2:

                new_height = st.number_input(
                    "Room Height (meters)",
                    min_value=0.5,
                    max_value=float(design["width"]),
                    value=float(selected_room["height"]),
                    step=0.5,
                    key=f"edit_height_{selected_index}"
                )

                new_y = st.number_input(
                    "Vertical Position (Y)",
                    min_value=0.0,
                    max_value=float(design["width"]),
                    value=float(selected_room["y"]),
                    step=0.5,
                    key=f"edit_y_{selected_index}"
                )

            st.markdown("### 📊 Updated Room Information")

            col1, col2, col3 = st.columns(3)

            col1.metric("Width", f"{new_width:.1f} m")
            col2.metric("Height", f"{new_height:.1f} m")
            col3.metric("Room Area", f"{new_width * new_height:.2f} m²")

            st.markdown("---")

            col1, col2 = st.columns(2)

            with col1:

                apply_changes = st.button(
                    "✅ Apply Room Changes",
                    use_container_width=True
                )

            with col2:

                reset_layout = st.button(
                    "🔄 Reset Original Layout",
                    use_container_width=True
                )

            # APPLY ROOM CHANGES

            if apply_changes:

                if new_x + new_width > design["length"]:

                    st.error(
                        "Room exceeds the horizontal plot boundary."
                    )

                elif new_y + new_height > design["width"]:

                    st.error(
                        "Room exceeds the vertical plot boundary."
                    )

                else:

                    updated_room = {
                        **selected_room,
                        "x": new_x,
                        "y": new_y,
                        "width": new_width,
                        "height": new_height,
                        "area": new_width * new_height
                    }

                    overlap_found = False

                    for index, other_room in enumerate(custom_layout):

                        if index == selected_index:
                            continue

                        overlap = (
                            updated_room["x"] < other_room["x"] + other_room["width"]
                            and updated_room["x"] + updated_room["width"] > other_room["x"]
                            and updated_room["y"] < other_room["y"] + other_room["height"]
                            and updated_room["y"] + updated_room["height"] > other_room["y"]
                        )

                        if overlap:

                            overlap_found = True

                            st.error(
                                f"Room overlaps with {other_room['name']}."
                            )

                            break

                    if not overlap_found:

                        custom_layout[selected_index] = updated_room

                        st.session_state.custom_layout = [
                            room.copy() for room in custom_layout
                        ]

                        st.session_state.fig_3d = None
                        st.session_state.glb_data = None

                        st.success("Room updated successfully!")

                        st.rerun()

            # RESET ORIGINAL LAYOUT

            if reset_layout:

                if st.session_state.original_layout is not None:

                    st.session_state.custom_layout = [
                        room.copy()
                        for room in st.session_state.original_layout
                    ]

                    st.session_state.fig_3d = None
                    st.session_state.glb_data = None

                    st.success("Original layout restored successfully!")

                    st.rerun()

                else:

                    st.warning("Original layout is not available.")

        else:

            st.warning(
                "Generate a floor plan before using the Room Editor."
            )

        # ----------------------------------------------------
        # OVERLAP DETECTION
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">🔍 Layout Validation</div>',
            unsafe_allow_html=True
        )

        overlapping_rooms = []

        for i in range(len(custom_layout)):

            for j in range(i + 1, len(custom_layout)):

                room1 = custom_layout[i]
                room2 = custom_layout[j]

                overlap_x = (
                    room1["x"] < room2["x"] + room2["width"]
                    and room1["x"] + room1["width"] > room2["x"]
                )

                overlap_y = (
                    room1["y"] < room2["y"] + room2["height"]
                    and room1["y"] + room1["height"] > room2["y"]
                )

                if overlap_x and overlap_y:

                    overlapping_rooms.append(
                        (room1["name"], room2["name"])
                    )

        if overlapping_rooms:

            st.warning("Some rooms overlap.")

            for room1, room2 in overlapping_rooms:
                st.write(f"⚠️ {room1} overlaps with {room2}")

        else:

            st.success("No room overlaps detected.")

        # ----------------------------------------------------
        # 2D FLOOR PLAN PREVIEW
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">🏠 2D Floor Plan Preview</div>',
            unsafe_allow_html=True
        )

        fig = generate_floor_plan(
            design["length"],
            design["width"],
            design["bedrooms"],
            design["bathrooms"],
            design["kitchen"],
            design["living_room"],
            design["parking"],
            design["layout_style"],
            custom_layout=custom_layout
        )

        st.pyplot(fig, use_container_width=True)

        # ----------------------------------------------------
        # ROOM DIMENSION VALIDATION
        # ----------------------------------------------------

        st.markdown("---")

        st.subheader("📏 Room Dimension Validation")

        validation_results = validate_room_dimensions(
            custom_layout,
            design["length"],
            design["width"]
        )

        if validation_results:

            validation_df = pd.DataFrame(validation_results)

            st.dataframe(
                validation_df,
                use_container_width=True,
                hide_index=True
            )

            errors = sum(
                1 for item in validation_results
                if item["Status"] == "Error"
            )

            warnings = sum(
                1 for item in validation_results
                if item["Status"] == "Warning"
            )

            passed = sum(
                1 for item in validation_results
                if item["Status"] == "Pass"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric("✅ Passed", passed)
            col2.metric("⚠️ Warnings", warnings)
            col3.metric("❌ Errors", errors)

            if errors > 0:
                st.error("Please correct the room dimension errors.")

            elif warnings > 0:
                st.warning("Some rooms need dimension improvements.")

            else:
                st.success("All validation checks passed!")

        else:

            st.info("No rooms available for validation.")

        # ----------------------------------------------------
        # ROOM ADJACENCY ANALYSIS
        # ----------------------------------------------------

        st.markdown("---")

        st.subheader("🏠 Room Adjacency Analysis")

        adjacency_results = analyze_room_adjacency(
            custom_layout
        )

        if adjacency_results:

            adjacency_df = pd.DataFrame(adjacency_results)

            st.dataframe(
                adjacency_df,
                use_container_width=True,
                hide_index=True
            )

            nearby_count = sum(
                1 for item in adjacency_results
                if item["Status"] == "Nearby"
            )

            far_count = sum(
                1 for item in adjacency_results
                if item["Status"] == "Far"
            )

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Nearby Room Pairs", nearby_count)

            with col2:
                st.metric("Distant Room Pairs", far_count)

        else:

            st.info("No room relationships available for analysis.")

        # ----------------------------------------------------
        # ROOM AREA ANALYSIS
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">📊 Room Area Analysis</div>',
            unsafe_allow_html=True
        )

        area_data = []

        for room in custom_layout:

            area = room["width"] * room["height"]

            area_data.append({
                "Room": room["name"],
                "Width (m)": round(room["width"], 2),
                "Height (m)": round(room["height"], 2),
                "Area (m²)": round(area, 2)
            })

        area_df = pd.DataFrame(area_data)

        st.dataframe(
            area_df,
            use_container_width=True,
            hide_index=True
        )

        if not area_df.empty:

            chart_data = area_df.set_index("Room")["Area (m²)"]

            st.bar_chart(chart_data)

        # ----------------------------------------------------
        # SPACE UTILIZATION ANALYSIS - UPDATED
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">📐 Space Utilization Analysis</div>',
            unsafe_allow_html=True
        )

        # Total plot area
        total_plot_area = (
            design["length"] * design["width"]
        )

        # Total room footprint area
        total_room_area = sum(
            room["width"] * room["height"]
            for room in custom_layout
        )

        # Unallocated plot area
        remaining_area = max(
            total_plot_area - total_room_area,
            0
        )

        # Illustrative circulation allowance
        circulation_area = total_room_area * 0.15

        # Estimated usable room allocation
        usable_room_area = max(
            total_room_area - circulation_area,
            0
        )

        # Plot coverage percentage
        utilization_percentage = (
            total_room_area / total_plot_area * 100
            if total_plot_area > 0 else 0
        )

        # Display area metrics
        col1, col2, col3 = st.columns(3)

        with col1:
            metric_card(
                "Total Plot Area",
                f"{total_plot_area:.2f} m²"
            )

        with col2:
            metric_card(
                "Room Footprint Area",
                f"{total_room_area:.2f} m²"
            )

        with col3:
            metric_card(
                "Unallocated Plot Area",
                f"{remaining_area:.2f} m²"
            )

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "Estimated Circulation Allowance",
                f"{circulation_area:.2f} m²"
            )

        with col2:
            st.metric(
                "Estimated Usable Room Allocation",
                f"{usable_room_area:.2f} m²"
            )

        # Plot coverage progress
        st.markdown("### 📊 Plot Coverage")

        st.progress(
            min(max(utilization_percentage / 100, 0), 1)
        )

        st.write(
            f"**Plot Coverage: {utilization_percentage:.2f}%**"
        )

        # Area distribution chart
        space_data = pd.DataFrame({
            "Area Type": [
                "Room Footprint",
                "Unallocated Plot"
            ],
            "Area": [
                total_room_area,
                remaining_area
            ]
        })

        st.bar_chart(
            space_data.set_index("Area Type")
        )

        # Status messages
        if total_room_area > total_plot_area:

            st.error(
                "Room area exceeds the total plot area."
            )

        elif utilization_percentage >= 95:

            st.warning(
                "High plot coverage. Consider reserving "
                "space for circulation and open areas."
            )

        elif utilization_percentage >= 70:

            st.info(
                "Moderate plot coverage."
            )

        else:

            st.success(
                "Good amount of unallocated plot area."
            )

        st.caption(
            "Circulation allowance is an illustrative 15% estimate, "
            "not an actual measured corridor area. "
            "The current layout geometry has not been changed."
        )

                # ----------------------------------------------------
        # IMPROVED LAYOUT QUALITY SCORE
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">⭐ Layout Quality Score</div>',
            unsafe_allow_html=True
        )

        # 1. Overlap Score (30 points)

        if len(overlapping_rooms) == 0:
            overlap_score = 30
        else:
            overlap_score = max(
                0,
                30 - len(overlapping_rooms) * 10
            )

        # 2. Dimension Validation Score (30 points)

        dimension_score = 30

        dimension_score -= errors * 10
        dimension_score -= warnings * 5

        dimension_score = max(
            0,
            dimension_score
        )

        # 3. Space Utilization Score (20 points)

        if 60 <= utilization_percentage <= 85:
            space_score = 20

        elif 40 <= utilization_percentage < 60:
            space_score = 15

        elif 85 < utilization_percentage <= 95:
            space_score = 12

        else:
            space_score = 5

        # 4. Room Adjacency Score (20 points)

        total_pairs = len(adjacency_results)

        if total_pairs > 0:

            nearby_count = sum(
                1 for item in adjacency_results
                if item["Status"] == "Nearby"
            )

            adjacency_score = (
                nearby_count / total_pairs
            ) * 20

        else:
            adjacency_score = 20

        # Final Score

        quality_score = int(
            overlap_score
            + dimension_score
            + space_score
            + adjacency_score
        )

        quality_score = min(
            max(quality_score, 0),
            100
        )

        # Display Score

        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Overall Layout Score",
                f"{quality_score}/100"
            )

            st.progress(quality_score / 100)

        with col2:

            if quality_score >= 85:
                st.success("Excellent Layout 🌟")

            elif quality_score >= 70:
                st.info("Good Layout 👍")

            elif quality_score >= 50:
                st.warning("Average Layout ⚠️")

            else:
                st.error("Needs Improvement ❌")

        # Score Breakdown

        st.markdown("### 📊 Score Breakdown")

        score_data = pd.DataFrame({
            "Criteria": [
                "Overlap Check",
                "Dimension Validation",
                "Space Utilization",
                "Room Adjacency"
            ],
            "Score": [
                overlap_score,
                dimension_score,
                space_score,
                round(adjacency_score, 2)
            ]
        })

        st.dataframe(
            score_data,
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "This is an experimental rule-based score, "
            "not a professional architectural assessment."
        )

        # ----------------------------------------------------
        # SAVE DESIGN
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">💾 Save Your Design</div>',
            unsafe_allow_html=True
        )

        if st.button(
            "💾 Save Design to Database",
            use_container_width=True
        ):

            save_design(
                design["design_name"],
                design["length"],
                design["width"],
                design["bedrooms"],
                design["bathrooms"],
                design["kitchen"],
                design["living_room"],
                design["parking"],
                design["layout_style"]
            )

            st.success("Design saved successfully!")

        st.caption(
            "The database currently saves design parameters. "
            "Custom room positions are not yet stored."
        )

        # ----------------------------------------------------
        # DOWNLOAD PNG AND PDF
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">📥 Download Your Design</div>',
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:

            png_buffer = io.BytesIO()

            fig.savefig(
                png_buffer,
                format="png",
                dpi=300,
                bbox_inches="tight"
            )

            png_buffer.seek(0)

            st.download_button(
                label="🖼️ Download Floor Plan PNG",
                data=png_buffer,
                file_name="archai_floor_plan.png",
                mime="image/png",
                use_container_width=True
            )

        with col2:

            pdf_buffer = generate_pdf(
                fig,
                design
            )

            st.download_button(
                label="📄 Download Floor Plan PDF",
                data=pdf_buffer,
                file_name="archai_floor_plan.pdf",
                mime="application/pdf",
                use_container_width=True
            )

        # ----------------------------------------------------
        # 3D VISUALIZATION
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">🏗️ 3D Floor Plan Visualization</div>',
            unsafe_allow_html=True
        )

        if st.button(
            "🌐 Generate 3D Visualization",
            use_container_width=True
        ):

            try:

                with st.spinner("Generating 3D visualization..."):

                    fig_3d = generate_3d_floor_plan(
                        design["length"],
                        design["width"],
                        design["bedrooms"],
                        design["bathrooms"],
                        design["kitchen"],
                        design["living_room"],
                        design["parking"],
                        design["layout_style"],
                        custom_layout=custom_layout
                    )

                    st.session_state.fig_3d = fig_3d

            except Exception as e:

                st.error(f"3D visualization failed: {e}")

        if st.session_state.fig_3d is not None:

            st.plotly_chart(
                st.session_state.fig_3d,
                use_container_width=True
            )

        # ----------------------------------------------------
        # GLB MODEL EXPORT
        # ----------------------------------------------------

        st.markdown("---")

        st.markdown(
            '<div class="section-title">📦 Export Customized 3D Model</div>',
            unsafe_allow_html=True
        )

        if st.button(
            "🏗️ Generate Customized 3D GLB Model",
            use_container_width=True
        ):

            try:

                with st.spinner("Creating customized 3D model..."):

                    model = generate_3d_model(
                        design["length"],
                        design["width"],
                        design["bedrooms"],
                        design["bathrooms"],
                        design["kitchen"],
                        design["living_room"],
                        design["parking"],
                        custom_layout=custom_layout
                    )

                    glb_data = model.export(
                        file_type="glb"
                    )

                    st.session_state.glb_data = glb_data

                st.success(
                    "Customized 3D model generated successfully!"
                )

            except Exception as e:

                st.error(
                    f"Unable to generate 3D model: {e}"
                )

        if st.session_state.glb_data is not None:

            st.download_button(
                label="📥 Download Customized 3D Model",
                data=st.session_state.glb_data,
                file_name="archai_customized_house.glb",
                mime="model/gltf-binary",
                use_container_width=True
            )

        st.caption(
            "The GLB export uses the current customized 2D room coordinates."
        )

        plt.close(fig)


# ============================================================
# MY DESIGNS
# ============================================================

elif page == "My Designs":

    st.markdown(
        '<div class="main-title">💾 My Saved Designs</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Manage your saved floor plans.</div>',
        unsafe_allow_html=True
    )

    designs = get_designs()

    if designs:

        st.success(
            f"You have saved {len(designs)} designs."
        )

        for design in designs:

            (
                design_id,
                design_name,
                length,
                width,
                bedrooms,
                bathrooms,
                kitchen,
                living_room,
                parking,
                layout_style,
                created_at
            ) = design

            with st.expander(
                f"🏠 {design_name} | ID: {design_id}"
            ):

                col1, col2 = st.columns(2)

                with col1:

                    st.write(f"📏 Length: {length} m")
                    st.write(f"📐 Width: {width} m")
                    st.write(f"🛏️ Bedrooms: {bedrooms}")
                    st.write(f"🚿 Bathrooms: {bathrooms}")

                with col2:

                    st.write(f"🍳 Kitchens: {kitchen}")
                    st.write(f"🛋️ Living Rooms: {living_room}")
                    st.write(f"🚗 Parking: {parking}")
                    st.write(f"🎨 Style: {layout_style}")

                st.write(f"📅 Created: {created_at}")

                if st.button(
                    "🗑️ Delete Design",
                    key=f"delete_{design_id}"
                ):

                    delete_design(design_id)

                    st.success("Design deleted successfully!")

                    st.rerun()

    else:

        st.info(
            "No saved designs found. Create your first floor plan!"
        )


# ============================================================
# ABOUT PROJECT
# ============================================================

elif page == "About Project":

    st.markdown(
        '<div class="main-title">ℹ️ About ArchAI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">AI-Powered Architectural Floor Plan Generation and Visualization System</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="info-card">
        <h2>🏠 Project Overview</h2>
        <p>
        ArchAI is a Python-based architectural floor plan
        generation and visualization application.
        </p>
        <p>
        It helps users create basic house layouts by entering
        plot dimensions and room requirements.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">⚙️ Technologies Used</div>',
        unsafe_allow_html=True
    )

    technologies = [
        ("Python", "Core programming language"),
        ("Streamlit", "Interactive web application"),
        ("Matplotlib", "2D floor plan visualization"),
        ("Plotly", "3D visualization"),
        ("SQLite", "Design storage"),
        ("ReportLab", "PDF generation"),
        ("Trimesh", "3D model export"),
        ("Pandas", "Room area analysis")
    ]

    for tech, description in technologies:

        st.markdown(
            f"""
            <div class="info-card">
                <h4>🔹 {tech}</h4>
                <p>{description}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.markdown(
        '<div class="section-title">✨ Main Features</div>',
        unsafe_allow_html=True
    )

    st.write("""
    - Smart rule-based floor plan generation.
    - Customizable room dimensions and positions.
    - Room overlap detection.
    - 2D floor plan visualization.
    - 3D floor plan visualization.
    - Room area analysis.
    - Space utilization analysis.
    - Layout quality score.
    - PDF and PNG downloads.
    - GLB 3D model export.
    - SQLite design management.
    """)

    st.warning(
        "ArchAI is a prototype for visualization and learning. "
        "Its generated layouts are not construction-ready drawings. "
        "A qualified architect or engineer should review all "
        "dimensions, structural requirements, building codes, "
        "ventilation, access and safety before construction."
    )

    st.markdown("""
    <div style='text-align:center; padding:20px;'>
        <h3>🏠 ArchAI</h3>
        <p>Smart Design. Better Spaces.</p>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.markdown("""
<div style='text-align:center; color:#64748b; padding:10px;'>
    🏠 ArchAI | AI-Powered Architectural Floor Plan Designer
    <br>
    Built with Python and Streamlit
</div>
""", unsafe_allow_html=True)