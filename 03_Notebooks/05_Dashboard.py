
# ============================================================
# ASTRA WATCH
# Near-Earth Asteroid Monitoring Dashboard
# ============================================================

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

from pathlib import Path


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="ASTRA WATCH | Asteroid Monitoring",
    page_icon="🪐",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# 2. SPACE THEME / CSS
# ============================================================

st.markdown("""
<style>

.stApp {
    background:
        radial-gradient(ellipse at 15% 15%,
        rgba(30, 65, 120, 0.25), transparent 45%),
        radial-gradient(ellipse at 85% 65%,
        rgba(70, 35, 100, 0.18), transparent 40%),
        #070B18;
    color: #EAF2FF;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #EAF2FF;
}

p, label {
    color: #B9C8E0;
}

[data-testid="stMetric"] {
    background: rgba(20, 34, 62, 0.85);
    border: 1px solid rgba(93, 153, 220, 0.25);
    padding: 18px;
    border-radius: 14px;
}

[data-testid="stMetricValue"] {
    color: #65D9FF;
}

.stButton button {
    border-radius: 10px;
}

div[data-testid="stRadio"] > div {
    gap: 8px;
}

div[data-testid="stRadio"] label {
    background: rgba(20, 34, 62, 0.8);
    padding: 10px 16px;
    border-radius: 10px;
    border: 1px solid #263B5B;
}

hr {
    border-color: #263B5B;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. PROJECT PATHS
# ============================================================

APP_DIR = Path(__file__).resolve().parent
PROJECT_DIR = APP_DIR.parent

DATA_FOLDER = PROJECT_DIR / "05_Merged_Data"

csv_files = list(DATA_FOLDER.glob("*.csv"))

if len(csv_files) != 1:
    st.error(
        "Check your 05_Merged_M_Data folder. "
        "It should contain exactly one merged CSV file."
    )
    st.stop()

CSV_PATH = csv_files[0]


# ============================================================
# 4. LOAD AND CLEAN MERGED DATA
# ============================================================

@st.cache_data
def load_data(path):

    df = pd.read_csv(path)

    df.columns = df.columns.str.strip()

    # Correct column aliases
    aliases = {
        "designation": ["pdes", "des"],
        "pha": ["is_pha"],
        "diameter_km": ["diameter"],
        "velocity_km_s": ["v_rel"],
        "moid_au": ["moid"],
        "e": ["eccentricity"],
        "i": ["inclination"],
        "n_observations": ["n", "observations"],
        "data_arc_days": ["data_arc"]
    }

    for standard, alternatives in aliases.items():

        if standard not in df.columns:

            for alternative in alternatives:

                if alternative in df.columns:
                    df.rename(
                        columns={alternative: standard},
                        inplace=True
                    )
                    break

    # Actual required columns
    required = [
        "designation",
        "pha",
        "diameter_km",
        "dist_lunar",
        "velocity_km_s",
        "moid_au",
        "e",
        "i",
        "n_observations",
        "data_arc_days"
    ]

    missing = [
        col for col in required
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    # Convert numerical columns
    numeric_columns = [
        "diameter_km",
        "dist_lunar",
        "distance_au",
        "velocity_km_s",
        "moid_au",
        "e",
        "i",
        "n_observations",
        "data_arc_days"
    ]

    for col in numeric_columns:

        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

    # Clean PHA classification
    def convert_pha(value):

        if pd.isna(value):
            return np.nan

        if isinstance(value, (bool, np.bool_)):
            return bool(value)

        value = str(value).strip().lower()

        if value in ["true", "1", "1.0", "yes", "y", "pha"]:
            return True

        if value in ["false", "0", "0.0", "no", "n", "non-pha"]:
            return False

        return np.nan

    df["pha"] = df["pha"].apply(convert_pha)

    # Clean designation
    df["designation"] = (
        df["designation"].astype("string").str.strip()
    )

    return df


try:
    merged_data = load_data(str(CSV_PATH))

except Exception as error:
    st.error(f"Data loading error: {error}")
    st.stop()


# ============================================================
# 5. CREATE ONE RECORD PER ASTEROID
# ============================================================

# Select the closest recorded approach for each asteroid

asteroids = (
    merged_data
    .sort_values("dist_lunar", na_position="last")
    .drop_duplicates(subset="designation")
    .copy()
)

asteroids["PHA_group"] = asteroids["pha"].map({
    True: "PHA",
    False: "Non-PHA"
}).fillna("Unknown")


# ============================================================
# 6. CREATE EXPERIMENTAL MONITORING SCORE
# ============================================================

def percentile_score(series, reverse=False):

    score = series.rank(pct=True)

    if reverse:
        score = 1 - score

    return score.fillna(0.5)


# Size score: larger asteroids receive higher scores
asteroids["size_score"] = percentile_score(
    asteroids["diameter_km"]
)

# Distance score: closer approaches receive higher scores
asteroids["distance_score"] = percentile_score(
    asteroids["dist_lunar"],
    reverse=True
)

# Velocity score: higher velocities receive higher scores
asteroids["velocity_score"] = percentile_score(
    asteroids["velocity_km_s"]
)

# PHA score
asteroids["pha_score"] = asteroids["pha"].map({
    True: 1.0,
    False: 0.0
}).fillna(0.5)

# Coverage score: fewer observations receive higher scores
asteroids["coverage_score"] = percentile_score(
    asteroids["n_observations"],
    reverse=True
)

# Combine all scores
asteroids["monitoring_score"] = (
    0.25 * asteroids["size_score"] +
    0.25 * asteroids["distance_score"] +
    0.15 * asteroids["velocity_score"] +
    0.25 * asteroids["pha_score"] +
    0.10 * asteroids["coverage_score"]
) * 100


# Candidate selection
candidates = asteroids[
    (asteroids["pha"] == True) &
    (asteroids["diameter_km"] >= 0.14) &
    (asteroids["dist_lunar"] <= 10)
].copy()

candidates = candidates.sort_values(
    "monitoring_score",
    ascending=False
)


# ============================================================
# 7. DARK PLOTLY THEME
# ============================================================

def style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(15,25,45,0.7)",
        font=dict(
            color="#EAF2FF",
            family="Arial"
        ),
        height=height,
        margin=dict(
            l=35,
            r=35,
            t=55,
            b=35
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)"
        )
    )

    return fig


# ============================================================
# 8. INTERACTIVE 3D ASTEROID
# ============================================================

def create_asteroid():

    u = np.linspace(0, 2 * np.pi, 90)
    v = np.linspace(0, np.pi, 60)

    U, V = np.meshgrid(u, v)

    roughness = (
        1
        + 0.07 * np.sin(5 * U) * np.sin(4 * V)
        + 0.04 * np.cos(8 * U + 2 * V)
        + 0.025 * np.sin(12 * V)
    )

    X = roughness * np.sin(V) * np.cos(U)
    Y = roughness * np.sin(V) * np.sin(U)
    Z = 0.85 * roughness * np.cos(V)

    fig = go.Figure(
        data=[
            go.Surface(
                x=X,
                y=Y,
                z=Z,
                colorscale=[
                    [0, "#292A32"],
                    [0.3, "#65616A"],
                    [0.6, "#A39A8A"],
                    [1, "#D1BCA0"]
                ],
                showscale=False,
                lighting=dict(
                    ambient=0.35,
                    diffuse=0.85,
                    roughness=0.95,
                    specular=0.15
                ),
                lightposition=dict(
                    x=100,
                    y=100,
                    z=100
                )
            )
        ]
    )

    fig.update_layout(
        scene=dict(
            bgcolor="rgba(0,0,0,0)",
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            zaxis=dict(visible=False),
            aspectmode="data",
            camera=dict(
                eye=dict(x=1.6, y=1.6, z=1.2)
            )
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=0, r=0, t=0, b=0),
        height=350,
        showlegend=False
    )

    return fig


# ============================================================
# 9. HEADER AND NAVIGATION
# ============================================================

st.markdown("""
<h1 style='color:#65D9FF; font-size:38px;'>
    🪐 ASTRA WATCH
</h1>

<p style='font-size:15px; color:#A9BEDA;'>
    NEAR-EARTH ASTEROID MONITORING & ANALYSIS CENTER
</p>
""", unsafe_allow_html=True)

st.markdown("---")

pages = {
    "Overview": "🏠  Overview",
    "Explorer": "🔭  Asteroid Explorer",
    "Encounters": "🌍  Earth Encounters",
    "Orbits": "🪐  Orbital Lab",
    "Observations": "📡  Observation Watch",
    "Priority": "🎯  Priority Center"
}

selected_page = st.radio(
    "Dashboard Navigation",
    options=list(pages.keys()),
    format_func=lambda x: pages[x],
    horizontal=True,
    label_visibility="collapsed"
)

st.markdown("---")


# ============================================================
# 10. MISSION CONTROL - OVERVIEW
# ============================================================

if selected_page == "Overview":

    st.title("🚀 Mission Control")

    st.caption(
        "An interactive overview of our merged asteroid dataset."
    )

    total = len(asteroids)

    pha_count = int((asteroids["pha"] == True).sum())
    non_pha_count = int((asteroids["pha"] == False).sum())
    unknown_count = int(asteroids["pha"].isna().sum())

    closest = asteroids["dist_lunar"].min()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Unique Asteroids", f"{total:,}")
    col2.metric("PHA Asteroids", f"{pha_count:,}")
    col3.metric("Non-PHA Asteroids", f"{non_pha_count:,}")

    col4.metric(
        "Closest Recorded Approach",
        f"{closest:.2f} LD" if pd.notna(closest) else "N/A"
    )

    st.markdown("---")

    left, right = st.columns([1.1, 1])

    with left:

        st.subheader("🌑 3D Asteroid Model")

        st.caption(
            "Illustrative asteroid model. Drag to rotate and scroll to zoom."
        )

        st.plotly_chart(
            create_asteroid(),
            use_container_width=True
        )

    with right:

        st.subheader("Asteroid Classification")

        classification = (
            asteroids["PHA_group"]
            .value_counts()
            .reindex(["PHA", "Non-PHA", "Unknown"], fill_value=0)
            .rename_axis("Classification")
            .reset_index(name="Count")
        )

        fig = px.pie(
            classification,
            names="Classification",
            values="Count",
            hole=0.65,
            color="Classification",
            color_discrete_map={
                "PHA": "#FF7043",
                "Non-PHA": "#3D9BE9",
                "Unknown": "#9299A8"
            }
        )

        fig.update_traces(textinfo="percent+label")

        st.plotly_chart(
            style_chart(fig, 350),
            use_container_width=True
        )

    st.markdown("---")

    st.subheader("⭐ Monitoring Snapshot")

    top = asteroids.nlargest(10, "monitoring_score")

    fig = px.bar(
        top.sort_values("monitoring_score"),
        x="monitoring_score",
        y="designation",
        orientation="h",
        color="monitoring_score",
        color_continuous_scale="Turbo",
        labels={
            "monitoring_score": "Monitoring Score",
            "designation": "Asteroid"
        }
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True
    )


# ============================================================
# 11. ASTEROID EXPLORER
# ============================================================

elif selected_page == "Explorer":

    st.title("🔭 Asteroid Explorer")

    st.write("Search and investigate individual asteroids.")

    asteroid_names = sorted(
        asteroids["designation"].dropna().astype(str).unique()
    )

    if not asteroid_names:
        st.warning("No asteroid designations are available.")
        st.stop()

    selected_asteroid = st.selectbox(
        "Search asteroid designation",
        asteroid_names
    )

    selected = asteroids[
        asteroids["designation"].astype(str) == selected_asteroid
    ].iloc[0]

    st.markdown("---")

    st.subheader(f"Asteroid {selected_asteroid}")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("PHA Classification", selected["PHA_group"])

    c2.metric(
        "Diameter",
        f"{selected['diameter_km']:.3f} km"
        if pd.notna(selected["diameter_km"]) else "N/A"
    )

    c3.metric(
        "Closest Approach",
        f"{selected['dist_lunar']:.2f} LD"
        if pd.notna(selected["dist_lunar"]) else "N/A"
    )

    c4.metric(
        "Velocity",
        f"{selected['velocity_km_s']:.2f} km/s"
        if pd.notna(selected["velocity_km_s"]) else "N/A"
    )

    st.subheader("Orbital & Observation Information")

    details = {
        "Designation": selected["designation"],
        "PHA": selected["PHA_group"],
        "Diameter (km)": selected["diameter_km"],
        "MOID (AU)": selected["moid_au"],
        "Eccentricity": selected["e"],
        "Inclination (degrees)": selected["i"],
        "Observations": selected["n_observations"],
        "Data Arc (days)": selected["data_arc_days"],
        "Monitoring Score": round(selected["monitoring_score"], 2)
    }

    st.dataframe(
        pd.DataFrame(
            details.items(),
            columns=["Property", "Value"]
        ),
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# 12. EARTH ENCOUNTER ANALYSIS
# ============================================================

elif selected_page == "Encounters":

    st.title("🌍 Earth Encounter Analysis")

    st.write(
        "Explore asteroid approach distances, velocities, and physical sizes."
    )

    valid_distances = asteroids["dist_lunar"].dropna()

    if valid_distances.empty:
        st.warning("No valid Earth-approach distances available.")
        st.stop()

    max_distance = float(valid_distances.max())

    slider_max = max(10.0, max_distance)
    slider_value = min(50.0, slider_max)

    distance_limit = st.slider(
        "Maximum approach distance (Lunar Distances)",
        min_value=1.0,
        max_value=slider_max,
        value=slider_value
    )

    filtered = asteroids[
        asteroids["dist_lunar"].notna() &
        (asteroids["dist_lunar"] <= distance_limit)
    ]

    st.metric(
        "Asteroids within selected distance",
        f"{len(filtered):,}"
    )

    fig = px.histogram(
        asteroids.dropna(subset=["dist_lunar"]),
        x="dist_lunar",
        color="PHA_group",
        nbins=45,
        marginal="box",
        color_discrete_map={
            "PHA": "#FF7043",
            "Non-PHA": "#3D9BE9",
            "Unknown": "#9299A8"
        },
        labels={
            "dist_lunar": "Closest Recorded Approach (LD)"
        }
    )

    st.subheader("Earth-Approach Distribution")

    st.plotly_chart(
        style_chart(fig, 430),
        use_container_width=True
    )

    scatter_data = filtered.dropna(
        subset=["diameter_km", "dist_lunar", "velocity_km_s"]
    )

    st.subheader("Asteroid Size vs Earth Distance")

    if not scatter_data.empty:

        fig = px.scatter(
            scatter_data,
            x="diameter_km",
            y="dist_lunar",
            color="PHA_group",
            size="velocity_km_s",
            hover_name="designation",
            log_x=True,
            log_y=True,
            color_discrete_map={
                "PHA": "#FF7043",
                "Non-PHA": "#3D9BE9",
                "Unknown": "#9299A8"
            },
            labels={
                "diameter_km": "Diameter (km)",
                "dist_lunar": "Closest Recorded Approach (LD)",
                "velocity_km_s": "Velocity (km/s)"
            }
        )

        st.plotly_chart(
            style_chart(fig, 480),
            use_container_width=True
        )

    else:
        st.info("No valid records for this scatter plot.")


# ============================================================
# 13. ORBITAL LABORATORY
# ============================================================

elif selected_page == "Orbits":

    st.title("🪐 Orbital Laboratory")

    st.write("Investigate asteroid orbital characteristics.")

    left, right = st.columns(2)

    with left:

        orbital = asteroids.dropna(subset=["e", "i"])

        st.subheader("Eccentricity vs Inclination")

        if not orbital.empty:

            fig = px.scatter(
                orbital,
                x="i",
                y="e",
                color="PHA_group",
                hover_name="designation",
                color_discrete_map={
                    "PHA": "#FF7043",
                    "Non-PHA": "#3D9BE9",
                    "Unknown": "#9299A8"
                },
                labels={
                    "i": "Inclination (Degrees)",
                    "e": "Eccentricity"
                }
            )

            st.plotly_chart(
                style_chart(fig, 430),
                use_container_width=True
            )

        else:
            st.info("No valid orbital records available.")

    with right:

        orbital = asteroids.dropna(
            subset=["moid_au", "dist_lunar"]
        )

        orbital = orbital[
            (orbital["moid_au"] > 0) &
            (orbital["dist_lunar"] > 0)
        ]

        st.subheader("MOID vs Actual Approach")

        if not orbital.empty:

            fig = px.scatter(
                orbital,
                x="moid_au",
                y="dist_lunar",
                color="PHA_group",
                hover_name="designation",
                log_x=True,
                log_y=True,
                color_discrete_map={
                    "PHA": "#FF7043",
                    "Non-PHA": "#3D9BE9",
                    "Unknown": "#9299A8"
                },
                labels={
                    "moid_au": "MOID (AU)",
                    "dist_lunar": "Closest Recorded Approach (LD)"
                }
            )

            st.plotly_chart(
                style_chart(fig, 430),
                use_container_width=True
            )

        else:
            st.info("No valid MOID and approach records available.")


# ============================================================
# 14. OBSERVATION WATCH
# ============================================================

elif selected_page == "Observations":

    st.title("📡 Observation Watch")

    st.write(
        "Investigate how extensively our asteroids have been observed."
    )

    observation_data = asteroids.dropna(
        subset=[
            "n_observations",
            "data_arc_days",
            "PHA_group"
        ]
    )

    left, right = st.columns(2)

    with left:

        st.subheader("Observation Count")

        if not observation_data.empty:

            # Log scale requires strictly positive values
            plot_data = observation_data[
                observation_data["n_observations"] > 0
            ]

            if not plot_data.empty:

                fig = px.box(
                    plot_data,
                    x="PHA_group",
                    y="n_observations",
                    color="PHA_group",
                    points=False,
                    log_y=True,
                    color_discrete_map={
                        "PHA": "#FF7043",
                        "Non-PHA": "#3D9BE9",
                        "Unknown": "#9299A8"
                    },
                    labels={
                        "n_observations": "Number of Observations"
                    }
                )

                st.plotly_chart(
                    style_chart(fig, 430),
                    use_container_width=True
                )

            else:
                st.info("No positive observation counts available.")

        else:
            st.info("No observation data available.")

    with right:

        st.subheader("Observational Data Arc")

        plot_data = observation_data[
            observation_data["data_arc_days"] > 0
        ]

        if not plot_data.empty:

            fig = px.box(
                plot_data,
                x="PHA_group",
                y="data_arc_days",
                color="PHA_group",
                points=False,
                log_y=True,
                color_discrete_map={
                    "PHA": "#FF7043",
                    "Non-PHA": "#3D9BE9",
                    "Unknown": "#9299A8"
                },
                labels={
                    "data_arc_days": "Observation Arc (Days)"
                }
            )

            st.plotly_chart(
                style_chart(fig, 430),
                use_container_width=True
            )

        else:
            st.info("No positive data arc values available.")

    st.markdown("---")

    st.subheader("Asteroids with Limited Observation Coverage")

    limited = observation_data.sort_values(
        ["n_observations", "data_arc_days"]
    ).head(20)

    st.dataframe(
        limited[
            [
                "designation",
                "PHA_group",
                "diameter_km",
                "dist_lunar",
                "n_observations",
                "data_arc_days"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )


# ============================================================
# 15. MONITORING PRIORITY CENTER
# ============================================================

elif selected_page == "Priority":

    st.title("🎯 Monitoring Priority Center")

    st.write(
        "Explore asteroids selected for further monitoring "
        "using our experimental priority framework."
    )

    st.info(
        "Our monitoring score is an exploratory research index. "
        "It is not an official NASA risk score or impact probability."
    )

    min_score = st.slider(
        "Minimum monitoring score",
        min_value=0,
        max_value=100,
        value=50
    )

    ranked = asteroids[
        asteroids["monitoring_score"] >= min_score
    ].sort_values(
        "monitoring_score",
        ascending=False
    )

    col1, col2 = st.columns(2)

    col1.metric(
        "Asteroids above selected score",
        f"{len(ranked):,}"
    )

    col2.metric(
        "PHA candidates meeting our selection criteria",
        f"{len(candidates):,}"
    )

    st.subheader("Top 20 Monitoring Scores")

    top_ranked = ranked.head(20).sort_values(
        "monitoring_score"
    )

    if not top_ranked.empty:

        fig = px.bar(
            top_ranked,
            x="monitoring_score",
            y="designation",
            orientation="h",
            color="monitoring_score",
            color_continuous_scale="Turbo",
            labels={
                "monitoring_score": "Monitoring Score",
                "designation": "Asteroid"
            }
        )

        st.plotly_chart(
            style_chart(fig, 550),
            use_container_width=True
        )

    else:
        st.info("No asteroids meet the selected score.")

    st.subheader("Monitoring Candidate Table")

    candidate_columns = [
        "designation",
        "diameter_km",
        "dist_lunar",
        "velocity_km_s",
        "n_observations",
        "monitoring_score"
    ]

    st.dataframe(
        candidates[candidate_columns],
        use_container_width=True,
        hide_index=True
    )

    # Download filtered results
    csv_download = ranked.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        "⬇ Download Monitoring Results",
        data=csv_download,
        file_name="asteroid_monitoring_results.csv",
        mime="text/csv"
    )


# ============================================================
# 16. FOOTER
# ============================================================

st.markdown("---")

st.markdown("""
<div style='text-align:center; color:#8098B9;'>

    <h4 style='color:#65D9FF;'>ASTRA WATCH</h4>

    <p>Near-Earth Asteroid Monitoring & Analysis System</p>

    <p>Academic Data Science Project | Interactive Dashboard</p>

</div>
""", unsafe_allow_html=True)
