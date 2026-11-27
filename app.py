import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Supply Chain Time Machine",
    page_icon="🚢",
    layout="wide"
)
# --------------------------------

# --------------------------------
# SHARED SIMULATED SHIPMENT DATA
# --------------------------------
# Fictional data shared by every module; defined globally to prevent
# NameError issues when a page accesses the shared shipment/risk data.

data = {
    "Shipment ID": ["STM-001", "STM-002", "STM-003", "STM-004", "STM-005", "STM-006",
                    "STM-007", "STM-008", "STM-009", "STM-010", "STM-011", "STM-012"],
    "Origin": ["Singapore", "Shanghai", "Dubai", "Mumbai", "Rotterdam", "Singapore",
               "Tokyo", "Dubai", "Mumbai", "Shanghai", "Singapore", "Rotterdam"],
    "Destination": ["Dubai", "Rotterdam", "London", "Singapore", "New York", "Rotterdam",
                    "Los Angeles", "Mumbai", "London", "Dubai", "Tokyo", "Singapore"],
    "Status": ["Delayed", "On Time", "At Risk", "Delayed", "On Time", "At Risk",
               "On Time", "Delayed", "On Time", "At Risk", "Delayed", "On Time"],
    "Cargo Value ($)": [125000, 185000, 95000, 110000, 210000, 85000,
                        145000, 130000, 75000, 165000, 90000, 120000],
    "Delay (Days)": [3, 0, 1, 4, 0, 2, 0, 3, 0, 1, 5, 0]
}
df = pd.DataFrame(data)


def calculate_risk(row):
    """Illustrative rule-based risk score; this is not a trained AI model."""
    score = 0
    if row["Status"] == "Delayed":
        score += 40
    elif row["Status"] == "At Risk":
        score += 25
    if row["Origin"] == "Singapore" or row["Destination"] == "Singapore":
        score += 30
    if row["Origin"] == "Shanghai" or row["Destination"] == "Shanghai":
        score += 10
    value = row["Cargo Value ($)"]
    if value > 150000:
        score += 20
    elif value > 80000:
        score += 10
    return min(score, 100)


def classify_risk(score):
    if score >= 60:
        return "HIGH RISK"
    if score >= 30:
        return "MEDIUM RISK"
    return "LOW RISK"


risk_df = df.copy()
risk_df["Risk Score"] = risk_df.apply(calculate_risk, axis=1)
risk_df["Predicted Risk"] = risk_df["Risk Score"].apply(classify_risk)
high_risk = int((risk_df["Predicted Risk"] == "HIGH RISK").sum())
medium_risk = int((risk_df["Predicted Risk"] == "MEDIUM RISK").sum())
low_risk = int((risk_df["Predicted Risk"] == "LOW RISK").sum())

# GLOBAL NAVY THEME
# --------------------------------

st.markdown("""
<style>

/* CLEAN NAVY BACKGROUND */

.stApp {
    background: linear-gradient(
        135deg,
        #071525 0%,
        #0b1d32 55%,
        #102943 100%
    );
    color: #eaf6ff;
}

/* MAIN CONTENT */

[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #061321 !important;
    border-right: 1px solid #1b4968;
}

[data-testid="stSidebar"] * {
    color: #e4f4ff;
}

/* HEADINGS */

h1 {
    color: #f1faff !important;
    font-weight: 800 !important;
}

h2 {
    color: #8be1ff !important;
}

h3 {
    color: #65d9ff !important;
}

/* KPI CARDS */

div[data-testid="stMetric"] {
    background: rgba(14, 34, 54, 0.95);
    border: 1px solid rgba(66, 184, 235, 0.35);
    border-radius: 13px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] p {
    color: #9dbbd0 !important;
}

div[data-testid="stMetricValue"] {
    color: #ffffff !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(135deg, #103653, #087ba8);
    color: white;
    border: 1px solid #38bce9;
    border-radius: 8px;
    font-weight: 700;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #087ba8, #11a9d9);
    border-color: #8beaff;
    color: white;
}

/* TABLES */

[data-testid="stDataFrame"] {
    border: 1px solid #28516e;
    border-radius: 10px;
    overflow: hidden;
}

/* DIVIDERS */

hr {
    border-color: rgba(80, 170, 215, 0.25) !important;
}

</style>
""", unsafe_allow_html=True)
# --------------------------------
# MODULE 1: HOME
# --------------------------------

def render_home():

    import base64
    from pathlib import Path
    from io import BytesIO

    background = ""

    image_path = Path(__file__).parent / "supply_chain_mockup.png"

    try:
        from PIL import Image

        if image_path.exists():
            image = Image.open(image_path).convert("RGB")

            width, height = image.size

            image = image.crop((
                int(width * 0.34),
                int(height * 0.08),
                int(width * 0.83),
                int(height * 0.72)
            ))

            buffer = BytesIO()
            image.save(buffer, format="JPEG", quality=88)

            encoded = base64.b64encode(
                buffer.getvalue()
            ).decode("ascii")

            background = f"data:image/jpeg;base64,{encoded}"

    except Exception:
        background = ""

    # HOME SCREEN DESIGN

    st.html(f"""
    <style>

    .stm-hero {{
        background:
            linear-gradient(
                90deg,
                rgba(5,13,27,0.97),
                rgba(5,13,27,0.72),
                rgba(5,13,27,0.18)
            ),
            url("{background}");

        background-size: cover;
        background-position: center;

        border: 1px solid #1b4968;
        border-radius: 16px;

        padding: 30px 34px;
        min-height: 230px;

        margin: 4px 0 22px 0;

        box-shadow: 0 16px 40px rgba(0,0,0,0.24);
    }}

    .stm-eyebrow {{
        color: #60d8ff;
        font-size: 10px;
        letter-spacing: 2.5px;
        font-weight: 700;
    }}

    .stm-title {{
        color: #f4faff;
        font-size: 29px;
        font-weight: 800;
        margin: 20px 0 10px;
    }}

    .stm-sub {{
        color: #c6d8e8;
        font-size: 13px;
        line-height: 1.6;
    }}

    .stm-online {{
        color: #5cf0b0;
        font-size: 10px;
        letter-spacing: 1.8px;
        margin-top: 20px;
        font-weight: 700;
    }}

    .stm-section {{
        color: #dceaf7;
        font-size: 15px;
        font-weight: 700;
        letter-spacing: 0.5px;
        margin: 8px 0 12px;
    }}

    .stm-card {{
        background: linear-gradient(145deg, #0f1e31, #0c192a);
        border: 1px solid #203c55;
        border-radius: 12px;
        padding: 16px 17px;
        min-height: 108px;
        margin-bottom: 12px;
    }}

    .stm-card:hover {{
        border-color: #2d9ed4;
    }}

    .stm-name {{
        color: #75d9ff;
        font-size: 13px;
        font-weight: 700;
        margin: 6px 0;
    }}

    .stm-desc {{
        color: #9fb4c9;
        font-size: 11px;
        line-height: 1.5;
    }}

    </style>

    <div class="stm-hero">

        <div class="stm-eyebrow">
            GLOBAL LOGISTICS • DATA INTELLIGENCE • ANALYTICS
        </div>

        <div class="stm-title">
            🚢 SUPPLY CHAIN TIME MACHINE
        </div>

        <div class="stm-sub">
            Predict disruptions. Track global operations.
            Engineer recovery.
        </div>

        <div class="stm-online">
            ● SYSTEM ONLINE | SIMULATION ENVIRONMENT
        </div>

    </div>
    """)

    # OPERATIONS OVERVIEW

    st.markdown(
        '<div class="stm-section">GLOBAL OPERATIONS OVERVIEW</div>',
        unsafe_allow_html=True
    )

    a, b, c, d = st.columns(4)

    a.metric("INTELLIGENCE MODULES", "8")
    b.metric("SIMULATION MODE", "ACTIVE")
    c.metric("SYSTEM STATUS", "ONLINE")
    d.metric("DATA ENVIRONMENT", "SIMULATED")

    # MISSION BRIEF

    st.markdown(
        '<div class="stm-section">MISSION BRIEF</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <p style="color:#aebfd1; font-size:12px; line-height:1.7;">
        Explore a simulated global logistics network.
        Trigger disruptions, analyse shipment risks,
        and discover strategies to recover from
        supply-chain emergencies.
    </p>
    """, unsafe_allow_html=True)

    # MODULE CARDS

    st.markdown(
        '<div class="stm-section">INTELLIGENCE MODULES</div>',
        unsafe_allow_html=True
    )

    modules = [
        ("📡", "Command Centre",
         "Monitor global shipments and performance."),
        ("💥", "Disruption Simulator",
         "Model port closures and shipment impact."),
        ("🧠", "Recovery Strategy Engine",
         "Compare recovery cost and time."),
        ("⏳", "72-Hour Crisis Challenge",
         "Make decisions under pressure."),
        ("🌍", "Global Supply Chain Map",
         "Explore simulated shipping routes."),
        ("🤖", "Risk Prediction Engine",
         "Identify elevated shipment risks."),
        ("🚨", "Live Crisis Control Centre",
         "Monitor critical events and alerts."),
        ("🎬", "Presentation Mode",
         "Launch the project demonstration.")
    ]

    for i in range(0, len(modules), 2):

        col1, col2 = st.columns(2)

        for col, module in zip((col1, col2), modules[i:i+2]):

            with col:

                st.html(f"""
                    <div class="stm-card">
                        <div style="font-size:20px">{module[0]}</div>
                        <div class="stm-name">{module[1]}</div>
                        <div class="stm-desc">{module[2]}</div>
                    </div>
                """)

    st.caption(
        "Home plus 8 functional intelligence modules. Select a module from the sidebar to begin."
    )

# --------------------------------
# MODULE 2: COMMAND CENTRE
# --------------------------------

def render_command_centre():

    st.html("""
    <style>
    .cc-hero {
        background:
            radial-gradient(circle at 85% 20%, rgba(0,190,255,.20), transparent 35%),
            linear-gradient(120deg, #102b43, #071321 75%);
        border: 1px solid #17618a;
        border-radius: 18px;
        padding: 27px 30px;
        margin-bottom: 22px;
        box-shadow: 0 0 28px rgba(0,180,255,.08);
    }
    .cc-eyebrow {
        color: #55d9ff;
        font-size: 10px;
        letter-spacing: 3px;
        font-weight: 800;
    }
    .cc-heading {
        color: #f2faff;
        font-size: 29px;
        font-weight: 850;
        margin: 12px 0 5px;
    }
    .cc-sub {
        color: #9db8cc;
        font-size: 12px;
    }
    .cc-status {
        color: #52efb0;
        font-size: 10px;
        font-weight: 800;
        letter-spacing: 2px;
        margin-top: 17px;
    }
    .cc-label {
        color: #62dfff;
        font-size: 11px;
        font-weight: 800;
        letter-spacing: 2px;
        margin: 20px 0 12px;
    }
    .cc-card {
        background: linear-gradient(145deg,#142b42,#0b1b2d);
        border: 1px solid #244c69;
        border-radius: 13px;
        padding: 17px;
        min-height: 112px;
        margin-bottom: 12px;
    }
    .cc-card:hover {
        border-color: #43d5ff;
        box-shadow: 0 0 18px rgba(35,190,255,.12);
    }
    .cc-card-label {
        color: #9db8cc;
        font-size: 10px;
        letter-spacing: 1.3px;
        font-weight: 700;
    }
    .cc-card-value {
        color: #f1faff;
        font-size: 29px;
        font-weight: 800;
        margin-top: 10px;
    }
    .cc-card-note {
        color: #65dfff;
        font-size: 10px;
        margin-top: 5px;
    }
    .cc-panel {
        background: #0d1d30;
        border: 1px solid #203f59;
        border-radius: 14px;
        padding: 15px;
        margin: 8px 0 15px;
    }
    </style>
    """)

    # DATA CALCULATIONS

    total = len(df)
    delayed = len(df[df["Status"] == "Delayed"])
    at_risk = len(df[df["Status"] == "At Risk"])
    on_time = len(df[df["Status"] == "On Time"])

    total_cargo = df["Cargo Value ($)"].sum()

    performance = (
        on_time / total * 100 if total else 0
    )

    # CINEMATIC HEADER

    st.html("""
    <div class="cc-hero">
        <div class="cc-eyebrow">
            STM // GLOBAL OPERATIONS NETWORK
        </div>
        <div class="cc-heading">
            🌐 GLOBAL COMMAND CENTRE
        </div>
        <div class="cc-sub">
            Maritime intelligence • Shipment monitoring • Risk analytics
        </div>
        <div class="cc-status">
            ● SYSTEM OPERATIONAL &nbsp; | &nbsp; SIMULATION ACTIVE
        </div>
    </div>
    """)

    # KPI SECTION

    st.markdown(
        '<div class="cc-label">01 / FLEET PERFORMANCE</div>',
        unsafe_allow_html=True
    )

    kpis = [
        ("TOTAL SHIPMENTS", f"{total:02d}", "NETWORK VOLUME"),
        ("ON-TIME SHIPMENTS", f"{on_time:02d}", "SUCCESSFUL"),
        ("DELAYED SHIPMENTS", f"{delayed:02d}", "DELAY ALERT"),
        ("AT-RISK SHIPMENTS", f"{at_risk:02d}", "RISK MONITORING"),
    ]

    cols = st.columns(4)

    for col, item in zip(cols, kpis):
        with col:
            st.html(f"""
            <div class="cc-card">
                <div class="cc-card-label">{item[0]}</div>
                <div class="cc-card-value">{item[1]}</div>
                <div class="cc-card-note">● {item[2]}</div>
            </div>
            """)

    cols = st.columns(2)

    with cols[0]:
        st.html(f"""
        <div class="cc-card">
            <div class="cc-card-label">TOTAL CARGO VALUE</div>
            <div class="cc-card-value">${total_cargo:,.0f}</div>
            <div class="cc-card-note">SIMULATED CARGO EXPOSURE</div>
        </div>
        """)

    with cols[1]:
        st.html(f"""
        <div class="cc-card">
            <div class="cc-card-label">ON-TIME PERFORMANCE</div>
            <div class="cc-card-value">{performance:.1f}%</div>
            <div class="cc-card-note">NETWORK DELIVERY RATE</div>
        </div>
        """)

    # STATUS STRIP

    st.markdown(
        '<div class="cc-label">02 / OPERATIONAL STATUS</div>',
        unsafe_allow_html=True
    )

    st.html(f"""
    <div class="cc-panel">
        <div style="display:flex;justify-content:space-between;gap:10px;flex-wrap:wrap;">
            <div style="color:#52efb0;font-size:12px;font-weight:700;">
                ● ON TIME: {on_time}
            </div>
            <div style="color:#ff9b54;font-size:12px;font-weight:700;">
                ● DELAYED: {delayed}
            </div>
            <div style="color:#ffd45c;font-size:12px;font-weight:700;">
                ● AT RISK: {at_risk}
            </div>
        </div>
        <div style="display:flex;height:9px;border-radius:10px;overflow:hidden;margin-top:15px;background:#1a3045;">
            <div style="width:{on_time / total * 100 if total else 0}%;background:#35dda0;"></div>
            <div style="width:{delayed / total * 100 if total else 0}%;background:#ff914d;"></div>
            <div style="width:{at_risk / total * 100 if total else 0}%;background:#ffd45c;"></div>
        </div>
    </div>
    """)

    st.divider()

    # SHIPMENT DATABASE

    st.markdown(
        '<div class="cc-label">03 / SHIPMENT INTELLIGENCE DATABASE</div>',
        unsafe_allow_html=True
    )

    selected_status = st.selectbox(
        "FILTER BY SHIPMENT STATUS",
        ["All", "On Time", "Delayed", "At Risk"],
        key="dashboard_status_filter"
    )

    filtered = (
        df if selected_status == "All"
        else df[df["Status"] == selected_status]
    )

    st.dataframe(
        filtered,
        width="stretch",
        hide_index=True
    )

    st.caption("All shipment records are simulated.")

    st.divider()

    # ANALYTICS

    st.markdown(
        '<div class="cc-label">04 / NETWORK ANALYTICS</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns(2)

    with chart1:

        status_counts = df["Status"].value_counts().reset_index()
        status_counts.columns = ["Status", "Shipments"]

        fig1 = px.pie(
            status_counts,
            names="Status",
            values="Shipments",
            title="FLEET STATUS DISTRIBUTION",
            hole=0.65,
            color="Status",
            color_discrete_map={
                "On Time": "#35dda0",
                "Delayed": "#ff914d",
                "At Risk": "#ffd45c"
            }
        )

        fig1.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0d1d30",
            plot_bgcolor="#0d1d30",
            font_color="#dceaf7",
            title_font_color="#65dfff",
            margin=dict(t=55, b=20, l=10, r=10),
            legend_title_text=""
        )

        st.plotly_chart(fig1, width="stretch")

    with chart2:

        fig2 = px.bar(
            df,
            x="Shipment ID",
            y="Delay (Days)",
            color="Status",
            title="SHIPMENT DELAY MONITOR",
            color_discrete_map={
                "On Time": "#35dda0",
                "Delayed": "#ff914d",
                "At Risk": "#ffd45c"
            }
        )

        fig2.update_layout(
            template="plotly_dark",
            paper_bgcolor="#0d1d30",
            plot_bgcolor="#0d1d30",
            font_color="#dceaf7",
            title_font_color="#65dfff",
            xaxis_title="SHIPMENT",
            yaxis_title="DELAY (DAYS)",
            margin=dict(t=55, b=35, l=10, r=10)
        )

        fig2.update_xaxes(
            tickangle=-35,
            gridcolor="#20374d"
        )

        fig2.update_yaxes(
            gridcolor="#20374d"
        )

        st.plotly_chart(fig2, width="stretch")

    st.caption(
        "SUPPLY CHAIN TIME MACHINE | GLOBAL COMMAND CENTRE | SIMULATION"
    )

# --------------------------------
# MODULE 3: DISRUPTION SIMULATOR
# --------------------------------
def render_disruption_simulator():
    st.title("💥 DISRUPTION SIMULATOR")
    st.markdown("### What happens when a major shipping port shuts down?")
    st.info(
        "SIMULATION MODE: All scenarios and financial estimates are fictional "
        "and created for this educational project."
    )
    left, right = st.columns(2)
    with left:
        selected_port = st.selectbox(
            "Select the port to close",
            ["Singapore", "Dubai", "Shanghai", "Mumbai", "Rotterdam", "Tokyo"],
            key="sim_port"
        )
    with right:
        closure_days = st.slider(
            "Port closure duration (days)", 1, 14, 7, key="sim_days"
        )

    if st.button("🚨 SIMULATE PORT CLOSURE", width="stretch"):
        impacted = df[
            (df["Origin"] == selected_port) |
            (df["Destination"] == selected_port)
        ].copy()
        count = len(impacted)
        if count:
            impacted["Estimated Additional Delay"] = closure_days
            impacted["Estimated Financial Impact ($)"] = (
                impacted["Cargo Value ($)"] * 0.02 + closure_days * 2500
            )
            impact = impacted["Estimated Financial Impact ($)"].sum()
            cargo = impacted["Cargo Value ($)"].sum()
            st.error(f"🚨 CRISIS ALERT: {selected_port} PORT HAS BEEN CLOSED!")
            a, b, c = st.columns(3)
            a.metric("Affected Shipments", count)
            b.metric("Additional Delay", f"{closure_days} days")
            c.metric("Estimated Financial Impact", f"${impact:,.0f}")
            st.subheader("🚢 Affected Shipments")
            st.dataframe(impacted, width="stretch", hide_index=True)
            st.subheader("💰 Financial Impact Analysis")
            st.write(f"Total cargo value affected: ${cargo:,.0f}")
            st.write(f"Estimated total disruption cost: ${impact:,.0f}")
            st.caption(
                "Assumption: 2% of affected cargo value plus $2,500 per shipment "
                "per closure day. These are illustrative, not actual logistics costs."
            )
            st.success("SIMULATION COMPLETE — Supply chain impact identified.")
        else:
            st.warning("No shipments were found connected to this port.")

# --------------------------------
# MODULE 4: RECOVERY STRATEGY ENGINE
# --------------------------------
def render_recovery_engine():
    st.title("🧠 RECOVERY STRATEGY ENGINE")
    st.markdown("### Find the smartest way to recover from a supply chain crisis.")
    st.info("This engine uses fictional cost and time assumptions for education.")
    left, right = st.columns(2)
    with left:
        st.selectbox("Disrupted Port", ["Singapore", "Dubai", "Shanghai", "Mumbai"], key="recovery_port")
    with right:
        shipment_count = st.number_input(
            "Number of affected shipments", 1, 100, 4, key="recovery_shipments"
        )
    if st.button("🚀 GENERATE RECOVERY STRATEGIES", width="stretch"):
        strategies = pd.DataFrame({
            "Strategy": ["Alternative Port", "Alternative Supplier", "Express Air Freight"],
            "Estimated Cost ($)": [
                shipment_count * 8000, shipment_count * 12000, shipment_count * 18000
            ],
            "Recovery Time (Days)": [5, 8, 2]
        })
        strategies["Score"] = (
            strategies["Estimated Cost ($)"] / 1000
            + strategies["Recovery Time (Days)"] * 2
        )
        best = strategies.loc[strategies["Score"].idxmin()]
        st.success("RECOVERY ANALYSIS COMPLETE — Strategies generated!")
        st.subheader("📊 Strategy Comparison")
        st.dataframe(strategies.drop(columns=["Score"]), width="stretch", hide_index=True)
        st.subheader("🏆 Recommended Recovery Strategy")
        a, b, c = st.columns(3)
        a.metric("Recommended Strategy", best["Strategy"])
        b.metric("Estimated Recovery Cost", f"${best['Estimated Cost ($)']:,.0f}")
        c.metric("Estimated Recovery Time", f"{best['Recovery Time (Days)']} days")
        chart = px.bar(
            strategies, x="Strategy", y="Estimated Cost ($)",
            color="Strategy", title="Recovery Strategy Cost Comparison"
        )
        chart.update_layout(paper_bgcolor="#0b1120", plot_bgcolor="#0b1120", font_color="white")
        st.plotly_chart(chart, width="stretch")
        st.caption("Recommendation uses a simple combined cost-and-time score; all figures are simulated.")

# --------------------------------
# MODULE 5: 72-HOUR CRISIS CHALLENGE
# --------------------------------
def render_crisis_challenge():
    st.title("⏳ 72-HOUR CRISIS CHALLENGE")
    st.markdown("### You are now the Chief Supply Chain Officer.")
    st.error("EMERGENCY: Singapore port has closed unexpectedly!")
    st.write("Four shipments are affected. Restore operations within 72 hours.")
    st.info("All costs, timelines and outcomes are fictional.")
    a, b = st.columns(2)
    a.metric("Recovery Deadline", "72 Hours")
    b.metric("Affected Shipments", "4")
    choice = st.radio(
        "What action will you take?",
        ["Alternative Port", "Alternative Supplier", "Express Air Freight"],
        index=None,
        key="challenge_choice"
    )
    if st.button("🚀 SUBMIT MY DECISION", width="stretch"):
        if choice is None:
            st.warning("Please select a recovery strategy first.")
        else:
            options = {
                "Alternative Port": {"cost": 32000, "days": 5},
                "Alternative Supplier": {"cost": 48000, "days": 8},
                "Express Air Freight": {"cost": 72000, "days": 2}
            }
            result = options[choice]
            days, cost = result["days"], result["cost"]
            if days <= 3:
                score = 100 - cost / 10000
                outcome = "SUCCESS"
                st.success("🏆 CRISIS RESOLVED! Operations restored within 72 hours.")
            else:
                score = max(0, 50 - (days - 3) * 10)
                outcome = "DEADLINE MISSED"
                st.error("⚠️ Your strategy exceeded the 72-hour deadline.")
            x, y, z = st.columns(3)
            x.metric("Your Score", f"{score:.0f}/100")
            y.metric("Recovery Time", f"{days * 24} hours")
            z.metric("Recovery Cost", f"${cost:,.0f}")
            st.write(f"**Selected strategy:** {choice}")
            st.write(f"**Final outcome:** {outcome}")
            if outcome == "SUCCESS":
                st.balloons()
                st.success("Excellent crisis management! You met the deadline.")
            else:
                st.warning("Consider a faster recovery option when the deadline is critical.")
            st.caption("Scoring uses a fictional 72-hour deadline and illustrative costs.")

# --------------------------------
# MODULE 6: GLOBAL SUPPLY CHAIN MAP
# --------------------------------
def render_global_map():
    st.title("🌍 GLOBAL SUPPLY CHAIN MAP")
    st.markdown("### Track global shipping routes and monitor disruption zones.")
    st.info("SIMULATION MAP: All routes and shipment movements are fictional.")
    ports = {
        "Shanghai": (31.23, 121.47), "Singapore": (1.35, 103.82),
        "Dubai": (25.20, 55.27), "Rotterdam": (51.92, 4.48),
        "Mumbai": (19.08, 72.88), "Tokyo": (35.68, 139.69),
        "London": (51.51, -0.13), "New York": (40.71, -74.01),
        "Los Angeles": (34.05, -118.24)
    }
    routes = [ 
        ("Shanghai", "Rotterdam", "On Time"),
        ("Singapore", "Dubai", "Delayed"),
        ("Dubai", "London", "At Risk"),
        ("Rotterdam", "New York", "On Time"),
        ("Mumbai", "Singapore", "Delayed"),
        ("Tokyo", "Los Angeles", "On Time"),
        ("Shanghai", "Dubai", "At Risk"),
        ("Dubai", "Mumbai", "On Time"),
        ("Singapore", "Rotterdam", "Delayed"),
        ("Mumbai", "London", "On Time"),
        ("Tokyo", "Dubai", "At Risk"),
        ("Rotterdam", "Singapore", "On Time")
    ]
    colors = {"On Time": "#22c55e", "Delayed": "#f97316", "At Risk": "#eab308"}
    fig = go.Figure()
    for origin, destination, status in routes:
        lat1, lon1 = ports[origin]
        lat2, lon2 = ports[destination]
        fig.add_trace(go.Scattergeo(
            lon=[lon1, lon2], lat=[lat1, lat2], mode="lines",
            line=dict(width=2, color=colors[status]), opacity=0.7,
            showlegend=False,
            hovertemplate=f"{origin} → {destination}<br>Status: {status}<extra></extra>"
        ))
    for port, (lat, lon) in ports.items():
        closed = port == "Singapore"
        fig.add_trace(go.Scattergeo(
            lon=[lon], lat=[lat], mode="markers+text", text=[port],
            textposition="top center",
            marker=dict(
                size=13 if closed else 9,
                color="#ef4444" if closed else "#67e8f9",
                symbol="circle", line=dict(width=1, color="white")
            ),
            showlegend=False,
            hovertemplate=f"{port}<br>{'CLOSED — SIMULATED' if closed else 'Operational'}<extra></extra>"
        ))
    fig.update_layout(
        height=600, paper_bgcolor="#0b1120", font=dict(color="white"),
        margin=dict(l=0, r=0, t=20, b=0),
        geo=dict(
            projection_type="natural earth", bgcolor="#0b1120",
            showland=True, landcolor="#18283d", showocean=True,
            oceancolor="#081426", showcountries=True, countrycolor="#30445e",
            showcoastlines=True, coastlinecolor="#456078",
            lataxis_showgrid=True, lonaxis_showgrid=True,
            lataxis_gridcolor="#24364c", lonaxis_gridcolor="#24364c"
        )
    )
    st.plotly_chart(fig, width="stretch")
    a, b, c = st.columns(3)
    a.markdown("🟢 **On Time**")
    b.markdown("🟠 **Delayed**")
    c.markdown("🟡 **At Risk**")
    st.error("🔴 SINGAPORE: SIMULATED PORT CLOSURE")
    st.caption("Illustrative routes, not live vessel tracking.")

# --------------------------------
# MODULE 7: RISK PREDICTION ENGINE
# --------------------------------
def render_risk_engine():
    st.title("🤖 AI-STYLE RISK PREDICTION ENGINE")
    st.markdown("### Predict shipment risk using simulated operational conditions.")
    st.info(
        "This is a rule-based simulation using illustrative assumptions, "
        "not a trained AI model."
    )
    a, b, c = st.columns(3)
    a.metric("🔴 High Risk", high_risk)
    b.metric("🟠 Medium Risk", medium_risk)
    c.metric("🟢 Low Risk", low_risk)
    counts = risk_df["Predicted Risk"].value_counts().reindex(
        ["HIGH RISK", "MEDIUM RISK", "LOW RISK"], fill_value=0
    )
    chart = px.bar(
        x=counts.index, y=counts.values,
        labels={"x": "Risk Category", "y": "Number of Shipments"},
        title="Shipment Risk Distribution", color=counts.index,
        color_discrete_map={
            "HIGH RISK": "#ef4444", "MEDIUM RISK": "#f97316",
            "LOW RISK": "#22c55e"
        }
    )
    chart.update_layout(
        paper_bgcolor="#0b1120", plot_bgcolor="#0b1120",
        font=dict(color="white"), showlegend=False
    )
    st.plotly_chart(chart, width="stretch")
    st.subheader("📊 Shipment Risk Intelligence")
    st.dataframe(
        risk_df[[
            "Shipment ID", "Origin", "Destination", "Status",
            "Cargo Value ($)", "Risk Score", "Predicted Risk"
        ]],
        width="stretch", hide_index=True
    )
    st.subheader("🚨 Critical Risk Alerts")
    high_df = risk_df[risk_df["Predicted Risk"] == "HIGH RISK"]
    if len(high_df):
        for _, shipment in high_df.iterrows():
            st.error(
                f"{shipment['Shipment ID']} | {shipment['Origin']} → "
                f"{shipment['Destination']} | Risk Score: {shipment['Risk Score']}/100"
            )
    else:
        st.success("No high-risk shipments detected.")
    st.caption("Scores use fictional data and illustrative rules, not real-world forecasts.")

# --------------------------------
# MODULE 8: LIVE CRISIS CONTROL CENTRE
# --------------------------------
def render_live_control_centre():
    st.title("🚨 LIVE CRISIS CONTROL CENTRE")
    st.markdown("### Executive overview of global supply chain operations.")
    st.info("All operational information is based on simulated project data.")
    total = len(df)
    delayed = len(df[df["Status"] == "Delayed"])
    at_risk = len(df[df["Status"] == "At Risk"])
    on_time = len(df[df["Status"] == "On Time"])
    critical = high_risk + medium_risk
    health = round((on_time / total) * 100) if total else 0
    if high_risk >= 3 or health < 40:
        status, message = "CRITICAL", "Immediate recovery action required."
    elif high_risk >= 1 or delayed >= 2:
        status, message = "WARNING", "Supply chain disruption detected."
    else:
        status, message = "NORMAL", "Supply chain operations are stable."
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🌍 Supply Chain Health", f"{health}%")
    c2.metric("🚢 Total Shipments", total)
    c3.metric("⚠️ Shipments at Risk", critical)
    c4.metric("🔴 Delayed Shipments", delayed)
    st.divider()
    st.subheader("🚨 CURRENT CRISIS STATUS")
    if status == "CRITICAL":
        st.error(f"CRITICAL: {message}")
    elif status == "WARNING":
        st.warning(f"WARNING: {message}")
    else:
        st.success(f"NORMAL: {message}")
    st.subheader("📊 SUPPLY CHAIN PERFORMANCE")
    st.progress(min(max(health / 100, 0.0), 1.0))
    st.caption(f"{on_time} of {total} shipments are classified as on time.")
    st.subheader("📦 OPERATIONAL BREAKDOWN")
    a, b, c = st.columns(3)
    a.metric("On Time", on_time)
    b.metric("Delayed", delayed)
    c.metric("At Risk", at_risk)
    st.divider()
    st.subheader("🧠 EXECUTIVE RECOVERY RECOMMENDATION")
    if high_risk > 0:
        st.error("PRIORITY ACTION: Review high-risk shipments and activate alternative logistics arrangements.")
    elif delayed > 0:
        st.warning("RECOMMENDED ACTION: Monitor delayed shipments and review alternative transport routes.")
    else:
        st.success("RECOMMENDED ACTION: Maintain current operations and continue routine shipment monitoring.")
    st.subheader("📋 EXECUTIVE SITUATION REPORT")
    report = f"""
SUPPLY CHAIN TIME MACHINE — CRISIS REPORT

Total Shipments: {total}
On-Time Shipments: {on_time}
Delayed Shipments: {delayed}
At-Risk Shipments: {at_risk}

High-Risk Shipments: {high_risk}
Medium-Risk Shipments: {medium_risk}

Supply Chain Health: {health}%
Current Crisis Status: {status}

Recommended Action:
{message}

NOTE: All figures are generated using simulated project data.
"""
    st.code(report, language="text")
    st.caption("Supply Chain Time Machine | Executive Intelligence Dashboard")

# --------------------------------
# MODULE 9: PRESENTATION MODE
# --------------------------------
def render_presentation_mode():
    st.title("🎬 SUPPLY CHAIN TIME MACHINE — PRESENTATION MODE")
    st.markdown("### Interactive executive demonstration")
    st.info("DEMO MODE: Fictional shipment data and simulated disruption assumptions.")
    st.subheader("🌍 SCENARIO: SINGAPORE PORT CLOSURE")
    st.write("A simulated 7-day closure of Singapore port disrupts international shipment operations.")
    if st.button("🚨 LAUNCH CRISIS DEMONSTRATION", key="launch_presentation"):
        st.session_state["presentation_started"] = True
    if st.session_state.get("presentation_started", False):
        st.error("CRISIS ACTIVATED — SINGAPORE PORT CLOSED")
        affected = df[
            (df["Origin"] == "Singapore") | (df["Destination"] == "Singapore")
        ].copy()
        count = len(affected)
        cargo_value = affected["Cargo Value ($)"].sum()
        impact = cargo_value * 0.02 + count * 7 * 2500
        st.subheader("📊 BEFORE VS AFTER DISRUPTION")
        before, after = st.columns(2)
        with before:
            st.success("BEFORE DISRUPTION")
            st.metric("Affected Shipments", 0)
            st.metric("Disruption Cost", "$0")
        with after:
            st.error("AFTER DISRUPTION")
            st.metric("Affected Shipments", count)
            st.metric("Estimated Financial Impact", f"${impact:,.0f}")
        st.subheader("🚢 AFFECTED SHIPMENT DETAILS")
        st.dataframe(affected, width="stretch", hide_index=True)
        st.subheader("🧠 RECOVERY DECISION")
        st.write("Evaluate alternative ports to restore shipment movement.")
        st.success("RECOMMENDED STRATEGY: ALTERNATIVE PORT")
        st.write(f"Estimated recovery cost: ${count * 8000:,.0f}")
        st.write("Estimated recovery duration: 5 days")
        st.subheader("📋 EXECUTIVE CONCLUSION")
        st.info(
            "The simulation demonstrates how a port closure can affect shipment "
            "schedules and financial performance. Alternative routing can help "
            "restore operations."
        )
        st.caption("All figures are illustrative and based on simulated project assumptions.")
    else:
        st.warning("Presentation not started. Press the launch button to begin.")

# --------------------------------
# SIDEBAR NAVIGATION & PAGE ROUTING
# --------------------------------
st.sidebar.title("🚢 SUPPLY CHAIN TIME MACHINE")
st.sidebar.caption("GLOBAL LOGISTICS INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION MENU",
    [
        "🏠 Home",
        "📡 Command Centre",
        "💥 Disruption Simulator",
        "🧠 Recovery Strategy Engine",
        "⏳ 72-Hour Crisis Challenge",
        "🌍 Global Supply Chain Map",
        "🤖 Risk Prediction Engine",
        "🚨 Live Crisis Control Centre",
        "🎬 Presentation Mode"
    ],
    key="main_navigation"
)

# Render only the selected module.
if page == "🏠 Home":
    render_home()
elif page == "📡 Command Centre":
    render_command_centre()
elif page == "💥 Disruption Simulator":
    render_disruption_simulator()
elif page == "🧠 Recovery Strategy Engine":
    render_recovery_engine()
elif page == "⏳ 72-Hour Crisis Challenge":
    render_crisis_challenge()
elif page == "🌍 Global Supply Chain Map":
    render_global_map()
elif page == "🤖 Risk Prediction Engine":
    render_risk_engine()
elif page == "🚨 Live Crisis Control Centre":
    render_live_control_centre()
elif page == "🎬 Presentation Mode":
    render_presentation_mode()

# --------------------------------
# FOOTER
# --------------------------------
st.divider()
st.caption("SUPPLY CHAIN TIME MACHINE | Educational Simulation Prototype | 2026")
st.caption("SYSTEM ONLINE — All scenarios and shipment data are simulated.")
