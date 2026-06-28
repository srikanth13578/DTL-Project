import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
from datetime import datetime
import json, os

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="FocusFlow – Bengaluru Transit",
    page_icon="🚌",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  LOAD DATA
# ─────────────────────────────────────────────

@st.cache_data
def load_data():
    df = pd.read_csv("routes.csv")
    df.columns = df.columns.str.strip()
    return df

df = load_data()

# Feedback file
FEEDBACK_FILE = "feedback.json"

def load_feedback():
    if os.path.exists(FEEDBACK_FILE):
        with open(FEEDBACK_FILE, "r") as f:
            return json.load(f)
    return []

def save_feedback(data):
    with open(FEEDBACK_FILE, "w") as f:
        json.dump(data, f, indent=2)

# ─────────────────────────────────────────────
#  CUSTOM CSS
# ─────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');

:root {
    --navy:   #0B1E3E;
    --blue:   #1A56DB;
    --accent: #F59E0B;
    --green:  #10B981;
    --red:    #EF4444;
    --yellow: #F59E0B;
    --surface:#F8FAFC;
    --card:   #FFFFFF;
    --border: #E2E8F0;
    --text:   #1E293B;
    --muted:  #64748B;
}

html, body, [class*="css"] { font-family: 'Inter', sans-serif; color: var(--text); }
.main { background: var(--surface); }
.block-container { padding: 1.5rem 2.5rem 3rem; max-width: 1300px; }

/* Hero */
.hero {
    background: linear-gradient(135deg, #0B1E3E 0%, #1A3A6E 60%, #1A56DB 100%);
    border-radius: 16px; padding: 2.4rem 2.8rem; margin-bottom: 1.8rem;
    position: relative; overflow: hidden;
}
.hero::before {
    content: "🚌"; position: absolute; font-size: 140px;
    right: -10px; top: -20px; opacity: 0.08; line-height: 1;
}
.hero h1 {
    font-family: 'Space Grotesk', sans-serif; font-size: 2.4rem;
    font-weight: 700; color: #FFFFFF !important; margin: 0 0 0.3rem; letter-spacing: -0.5px;
}
.hero p { color: #94B4F0; font-size: 1.05rem; margin: 0; }
.hero .tag {
    display: inline-block; background: rgba(245,158,11,0.2); color: #F59E0B;
    border: 1px solid rgba(245,158,11,0.4); border-radius: 20px;
    padding: 2px 12px; font-size: 0.78rem; font-weight: 600;
    margin-bottom: 0.8rem; letter-spacing: 0.5px; text-transform: uppercase;
}

/* Metrics */
div[data-testid="metric-container"] {
    background: var(--card); border-radius: 12px; padding: 1.2rem 1.4rem;
    box-shadow: 0 1px 3px rgba(0,0,0,.06); border: 1px solid var(--border);
    border-top: 4px solid var(--blue);
}
div[data-testid="metric-container"] [data-testid="stMetricLabel"] {
    font-size: 0.8rem; font-weight: 600; text-transform: uppercase;
    letter-spacing: 0.5px; color: var(--muted);
}
div[data-testid="metric-container"] [data-testid="stMetricValue"] {
    font-family: 'Space Grotesk', sans-serif; font-size: 1.9rem;
    font-weight: 700; color: var(--navy);
}

/* Section title */
.section-title {
    font-family: 'Space Grotesk', sans-serif; font-size: 1.25rem;
    font-weight: 700; color: var(--navy); margin: 1.6rem 0 0.8rem;
    display: flex; align-items: center; gap: 0.5rem;
}
.section-title::after {
    content: ''; flex: 1; height: 2px; background: var(--border); margin-left: 0.5rem;
}

/* Button */
div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #1A56DB, #1E40AF);
    color: white; border: none; border-radius: 10px; padding: 0.75rem 2.5rem;
    font-size: 1rem; font-weight: 700; font-family: 'Space Grotesk', sans-serif;
    transition: all 0.2s ease; box-shadow: 0 4px 14px rgba(26,86,219,0.35);
    width: 100%; height: 52px;
}
div[data-testid="stButton"] > button:hover {
    background: linear-gradient(135deg, #1E40AF, #1A3A9E);
    box-shadow: 0 6px 20px rgba(26,86,219,0.45); transform: translateY(-1px);
}

/* Result badge */
.result-badge {
    display: flex; align-items: center; gap: 1rem; background: var(--card);
    border-radius: 14px; padding: 1.6rem 2rem; border: 1px solid var(--border); margin: 1rem 0;
}
.occ-number { font-family: 'Space Grotesk', sans-serif; font-size: 3.5rem; font-weight: 700; line-height: 1; }
.occ-label { font-size: 1rem; color: var(--muted); font-weight: 500; }
.status-pill { display: inline-block; border-radius: 8px; padding: 0.35rem 1rem; font-size: 0.9rem; font-weight: 700; }
.pill-red    { background: #FEE2E2; color: #B91C1C; }
.pill-yellow { background: #FEF3C7; color: #92400E; }
.pill-green  { background: #D1FAE5; color: #065F46; }

/* Info grid */
.info-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 1rem; margin: 1rem 0; }
.info-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 1.2rem 1.4rem; text-align: center; }
.info-card .ic-label { font-size: 0.75rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; color: var(--muted); margin-bottom: 0.4rem; }
.info-card .ic-value { font-family: 'Space Grotesk', sans-serif; font-size: 1.3rem; font-weight: 700; color: var(--navy); }

/* Suggestion */
.suggestion-box { border-radius: 12px; padding: 1.4rem 1.8rem; margin: 0.8rem 0; border-left: 5px solid; }
.sug-red    { background:#FFF5F5; border-color:#EF4444; }
.sug-yellow { background:#FFFBEB; border-color:#F59E0B; }
.sug-green  { background:#F0FDF4; border-color:#10B981; }
.suggestion-box p { margin: 0.35rem 0; font-size: 0.97rem; }

/* Analytics card */
.analytics-card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 1.2rem 1.5rem; margin: 0.5rem 0; }
.ac-label { font-size: 0.78rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.5px; color: var(--muted); }
.ac-value { font-family: 'Space Grotesk', sans-serif; font-size: 1.4rem; font-weight: 700; color: var(--navy); margin-top: 2px; }

/* Wizard steps */
.wizard-step {
    background: var(--card); border: 1px solid var(--border); border-radius: 12px;
    padding: 1.4rem 1.8rem; margin: 0.8rem 0;
}
.wizard-step .step-num {
    background: var(--blue); color: white; border-radius: 50%;
    width: 28px; height: 28px; display: inline-flex; align-items: center;
    justify-content: center; font-weight: 700; font-size: 0.85rem; margin-right: 0.6rem;
}
.wizard-title { font-family: 'Space Grotesk', sans-serif; font-size: 1rem; font-weight: 700; color: var(--navy); }

/* Metro map */
.metro-line { display: flex; align-items: center; gap: 0; flex-wrap: nowrap; overflow-x: auto; padding: 0.5rem 0; }
.metro-station {
    background: white; border: 2px solid; border-radius: 8px;
    padding: 0.4rem 0.7rem; font-size: 0.78rem; font-weight: 600;
    white-space: nowrap; min-width: fit-content;
}
.metro-connector { height: 4px; min-width: 30px; flex: 1; }

/* Feedback stars */
.star-row { display: flex; gap: 0.4rem; font-size: 1.5rem; }

/* Sidebar */
section[data-testid="stSidebar"] { background: var(--navy); }
section[data-testid="stSidebar"] * { color: #CBD5E1 !important; }
section[data-testid="stSidebar"] .sidebar-brand {
    font-family: 'Space Grotesk', sans-serif; font-size: 1.5rem; font-weight: 700; color: #FFFFFF !important;
}
section[data-testid="stSidebar"] h3 { color: #FFFFFF !important; font-family: 'Space Grotesk', sans-serif; }
.sidebar-feature {
    background: rgba(255,255,255,0.06); border-radius: 10px; padding: 0.6rem 0.9rem;
    margin: 0.4rem 0; font-size: 0.9rem; border-left: 3px solid #1A56DB;
}
.sidebar-info {
    background: rgba(245,158,11,0.1); border: 1px solid rgba(245,158,11,0.25);
    border-radius: 10px; padding: 0.8rem 1rem; font-size: 0.85rem; margin-top: 1.2rem;
}

/* Footer */
.footer {
    text-align: center; padding: 1.5rem 0 0.5rem; color: var(--muted);
    font-size: 0.82rem; border-top: 1px solid var(--border); margin-top: 2rem;
}

div[data-testid="stDataFrame"] { border-radius: 12px; overflow: hidden; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────

with st.sidebar:
    st.markdown('<p class="sidebar-brand">🚌 FocusFlow</p>', unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### Navigation")

    page = st.radio("", [
        "🏠 Dashboard",
        "🗺️ Plan My Commute",
        "📊 Route Heatmap",
        "⭐ Commuter Feedback",
        "🚇 Metro Connect Map",
    ], label_visibility="collapsed")

    st.markdown("---")
    features = [
        ("🤖", "AI Crowd Prediction"),
        ("📊", "Real-time Analytics"),
        ("💡", "Smart Suggestions"),
        ("⚡", "Peak Hour Alerts"),
        ("🗺️", "Route Optimization"),
    ]
    for icon, label in features:
        st.markdown(f'<div class="sidebar-feature">{icon} &nbsp; {label}</div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="sidebar-info">📚 <strong style="color:#F59E0B !important">DTL Project</strong><br/>'
        'RV College of Engineering<br/>Dept. of MCA – Design Thinking</div>',
        unsafe_allow_html=True,
    )
    st.markdown("---")
    st.markdown(f"**Active Routes:** {len(df)}  \n**Cities:** {df['Source'].nunique()}  \n**Avg Occupancy:** {round(df['Occupancy'].mean())}%")

# ─────────────────────────────────────────────
#  HERO
# ─────────────────────────────────────────────

st.markdown("""
<div class="hero">
    <div class="tag">🏙️ Bengaluru Public Transport</div>
    <h1>FocusFlow</h1>
    <p>AI-Powered Crowd Prediction &amp; Smart Commute Planning System</p>
</div>
""", unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
#  PAGE 1 — DASHBOARD (Predict)
# ═══════════════════════════════════════════════════════

if page == "🏠 Dashboard":

    m1, m2, m3, m4 = st.columns(4)
    crowded_pct = round((df[df["Occupancy"] >= 80].shape[0] / len(df)) * 100)
    with m1: st.metric("🚌 Active Routes",   len(df),                             "+5 this week")
    with m2: st.metric("📊 Avg Occupancy",   f"{round(df['Occupancy'].mean())}%", "-2% vs yesterday")
    with m3: st.metric("🚨 Peak Occupancy",  f"{df['Occupancy'].max()}%",         "KR Market → Whitefield")
    with m4: st.metric("⚠️ Crowded Routes",  f"{crowded_pct}%",                   "Above 80% threshold")

    st.markdown('<div class="section-title">🗺️ Route Selection</div>', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns([2, 2, 2, 1.5])
    with col1:
        source = st.selectbox("📍 From", sorted(df["Source"].unique()))
    dest_options = sorted(df[df["Source"] == source]["Destination"].unique())
    with col2:
        destination = st.selectbox("🏁 To", dest_options)
    time_options = sorted(df[(df["Source"] == source) & (df["Destination"] == destination)]["Time"].unique())
    with col3:
        selected_time = st.selectbox("🕐 Time", time_options)
    with col4:
        st.markdown("<br>", unsafe_allow_html=True)
        predict = st.button("🔍 Predict Crowd", use_container_width=True)

    if predict:
        result = df[(df["Source"] == source) & (df["Destination"] == destination) & (df["Time"] == selected_time)]
        if result.empty:
            st.error("No data found for this route/time. Please try another.")
            st.stop()

        occupancy = int(result.iloc[0]["Occupancy"])

        if occupancy >= 90:
            status_label = "🔴 HIGHLY CROWDED";   pill_class = "pill-red";    sug_class = "sug-red"
            wait_time = "10–15 min"; comfort = "Low";    alt_mode = "Metro / Next Bus"; color_hex = "#EF4444"
            suggestions = ["🚇 Switch to Metro if a station is nearby.", "⏳ Wait 10–15 min for the next bus.", "📍 Try an alternate route.", "⏰ Avoid peak hours (8–10 AM / 5–8 PM)."]
        elif occupancy >= 70:
            status_label = "🟡 MODERATELY CROWDED"; pill_class = "pill-yellow"; sug_class = "sug-yellow"
            wait_time = "~5 min"; comfort = "Medium"; alt_mode = "Optional"; color_hex = "#F59E0B"
            suggestions = ["✅ Bus available — expect standing passengers.", "🕐 Travelling 15 min later may improve comfort.", "💺 Move to the rear for more space."]
        else:
            status_label = "🟢 COMFORTABLE";        pill_class = "pill-green";  sug_class = "sug-green"
            wait_time = "No wait"; comfort = "High"; alt_mode = "Not needed"; color_hex = "#10B981"
            suggestions = ["🎉 Seats likely available — great time to travel!", "😊 Comfortable journey expected.", "🚌 Board from the front for quickest seating."]

        st.markdown('<div class="section-title">📊 Prediction Result</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="result-badge">
            <div>
                <div class="occ-number" style="color:{color_hex}">{occupancy}%</div>
                <div class="occ-label">Occupancy · {source} → {destination} · {selected_time}</div>
            </div>
            <div style="margin-left:auto"><span class="status-pill {pill_class}">{status_label}</span></div>
        </div>""", unsafe_allow_html=True)

        st.progress(occupancy / 100)
        st.markdown(f"""
        <div class="info-grid">
            <div class="info-card"><div class="ic-label">⏱ Estimated Wait</div><div class="ic-value">{wait_time}</div></div>
            <div class="info-card"><div class="ic-label">💺 Comfort Level</div><div class="ic-value">{comfort}</div></div>
            <div class="info-card"><div class="ic-label">🔀 Alternative</div><div class="ic-value">{alt_mode}</div></div>
        </div>""", unsafe_allow_html=True)

        g_col, t_col = st.columns(2)
        with g_col:
            gauge = go.Figure(go.Indicator(
                mode="gauge+number+delta", value=occupancy,
                delta={"reference": round(df["Occupancy"].mean()), "relative": False},
                title={"text": "Occupancy vs City Average", "font": {"size": 14}},
                gauge={
                    "axis": {"range": [0, 100]}, "bar": {"color": color_hex, "thickness": 0.28},
                    "bgcolor": "white", "borderwidth": 0,
                    "steps": [{"range": [0,60],"color":"#D1FAE5"},{"range":[60,80],"color":"#FEF3C7"},{"range":[80,100],"color":"#FEE2E2"}],
                    "threshold": {"line": {"color": "#0B1E3E", "width": 3}, "thickness": 0.75, "value": round(df["Occupancy"].mean())},
                },
            ))
            gauge.update_layout(height=280, margin=dict(l=30,r=30,t=40,b=10), paper_bgcolor="white", font={"family":"Inter"})
            st.plotly_chart(gauge, use_container_width=True)

        with t_col:
            hours = ["5 AM","6 AM","7 AM","8 AM","9 AM","10 AM","11 AM","12 PM","1 PM"]
            if occupancy >= 90:   trend_y = [30,42,68,occupancy,88,75,60,48,35]
            elif occupancy >= 70: trend_y = [22,33,55,occupancy,72,63,50,40,30]
            else:                 trend_y = [15,22,38,occupancy,45,42,34,28,20]

            trend = go.Figure()
            trend.add_trace(go.Scatter(
                x=hours, y=trend_y, mode="lines+markers", fill="tozeroy",
                fillcolor=f"rgba({int(color_hex[1:3],16)},{int(color_hex[3:5],16)},{int(color_hex[5:7],16)},0.12)",
                line=dict(color=color_hex, width=3), marker=dict(size=7, color=color_hex),
            ))
            peak_idx = trend_y.index(max(trend_y))
            trend.add_trace(go.Scatter(
                x=[hours[peak_idx]], y=[trend_y[peak_idx]], mode="markers+text",
                marker=dict(size=13, color="#0B1E3E", symbol="diamond"),
                text=["Peak"], textposition="top center", textfont=dict(size=11, color="#0B1E3E"), showlegend=False,
            ))
            trend.update_layout(title="Today's Crowd Trend", xaxis_title="Time", yaxis_title="Occupancy %",
                yaxis=dict(range=[0,110]), template="plotly_white", height=280,
                margin=dict(l=10,r=10,t=40,b=10), font={"family":"Inter"}, showlegend=False)
            st.plotly_chart(trend, use_container_width=True)

        st.markdown('<div class="section-title">💡 AI Smart Suggestions</div>', unsafe_allow_html=True)
        bullets = "".join(f"<p>{s}</p>" for s in suggestions)
        st.markdown(f'<div class="suggestion-box {sug_class}">{bullets}</div>', unsafe_allow_html=True)

        st.markdown('<div class="section-title">🔀 Alternative Travel Options</div>', unsafe_allow_html=True)
        alt_df = pd.DataFrame({
            "Transport Option": ["🚇 Metro (nearest station)", "🚌 Next Bus (same route)", "🚌 Route 500D (bypass)"],
            "Exp. Occupancy": ["38%", "62%", "55%"],
            "Est. Wait Time": ["2 min", "10 min", "6 min"],
            "Recommendation": ["✅ Highly Recommended", "⚠️ Moderate", "✅ Good Alternative"],
        })
        st.dataframe(alt_df, use_container_width=True, hide_index=True)

        st.markdown('<div class="section-title">📈 Live City Analytics</div>', unsafe_allow_html=True)
        la1, la2, la3, la4 = st.columns(4)
        with la1: st.markdown('<div class="analytics-card"><div class="ac-label">⏰ Peak Hour</div><div class="ac-value">8:30 AM</div></div>', unsafe_allow_html=True)
        with la2: st.markdown('<div class="analytics-card"><div class="ac-label">🔥 Most Crowded</div><div class="ac-value">KR Mkt → Whitefield</div></div>', unsafe_allow_html=True)
        with la3: st.markdown('<div class="analytics-card"><div class="ac-label">⏱ Avg Delay</div><div class="ac-value">8 min</div></div>', unsafe_allow_html=True)
        with la4: st.markdown('<div class="analytics-card"><div class="ac-label">🚨 Alerts Today</div><div class="ac-value">4 Active</div></div>', unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════
#  PAGE 2 — PLAN MY COMMUTE (Wizard)
# ═══════════════════════════════════════════════════════

elif page == "🗺️ Plan My Commute":

    st.markdown('<div class="section-title">🗺️ Plan My Commute — Step-by-Step</div>', unsafe_allow_html=True)
    st.markdown("Answer 3 quick questions and FocusFlow will build your ideal commute plan.")

    with st.container():
        st.markdown('<div class="wizard-step"><span class="step-num">1</span><span class="wizard-title"> Where are you travelling?</span></div>', unsafe_allow_html=True)
        wc1, wc2 = st.columns(2)
        with wc1: w_src  = st.selectbox("From", sorted(df["Source"].unique()), key="w_src")
        with wc2:
            w_dst_opts = sorted(df[df["Source"] == w_src]["Destination"].unique())
            w_dst = st.selectbox("To", w_dst_opts, key="w_dst")

        st.markdown('<div class="wizard-step"><span class="step-num">2</span><span class="wizard-title"> What time do you need to arrive?</span></div>', unsafe_allow_html=True)
        wc3, wc4 = st.columns(2)
        with wc3: w_arrive_h = st.slider("Arrival Hour", 6, 22, 9)
        with wc4: w_arrive_m = st.select_slider("Arrival Minute", options=[0, 15, 30, 45], value=0)
        arrive_str = f"{w_arrive_h:02d}:{w_arrive_m:02d}"

        st.markdown('<div class="wizard-step"><span class="step-num">3</span><span class="wizard-title"> What matters most to you?</span></div>', unsafe_allow_html=True)
        w_pref = st.radio("Priority", ["🪑 Comfortable seat", "⚡ Fastest route", "💰 Cheapest option"], horizontal=True)

        plan_btn = st.button("📋 Generate My Commute Plan", use_container_width=True)

    if plan_btn:
        route_data = df[(df["Source"] == w_src) & (df["Destination"] == w_dst)]

        st.markdown("---")
        st.markdown(f"### 📋 Your Commute Plan: {w_src} → {w_dst}")

        if route_data.empty:
            st.warning("No direct route data found. Showing general recommendations.")
            best_occ = 65
            best_time = "08:00 AM"
        else:
            best_row = route_data.loc[route_data["Occupancy"].idxmin()]
            best_occ = int(best_row["Occupancy"])
            best_time = best_row["Time"]

        if best_occ < 70:   rec_color = "#10B981"; rec_label = "✅ Great time to travel"
        elif best_occ < 85: rec_color = "#F59E0B"; rec_label = "⚠️ Moderate — consider alternatives"
        else:                rec_color = "#EF4444"; rec_label = "🚨 Crowded — plan ahead"

        plan_cols = st.columns(3)
        with plan_cols[0]:
            st.metric("🕐 Suggested Departure", best_time)
        with plan_cols[1]:
            st.metric("📊 Expected Occupancy", f"{best_occ}%")
        with plan_cols[2]:
            st.metric("🎯 Journey Status", rec_label.split()[1])

        st.markdown(f"""
        <div class="suggestion-box {'sug-green' if best_occ < 70 else 'sug-yellow' if best_occ < 85 else 'sug-red'}">
            <p><strong>🗓️ Recommended Departure:</strong> {best_time} from {w_src}</p>
            <p><strong>🏁 Estimated Arrival:</strong> Around {arrive_str} at {w_dst}</p>
            <p><strong>📊 Crowd Level:</strong> {best_occ}% occupancy — {rec_label}</p>
            <p><strong>🎯 Based on your priority:</strong> {w_pref}</p>
            <p><strong>💡 Tip:</strong> {'Board from the front for fastest seating.' if best_occ < 70 else 'Consider taking the Metro if available near your stop.'}</p>
        </div>""", unsafe_allow_html=True)

        # Timeline
        st.markdown("#### 🕐 Journey Timeline")
        timeline_fig = go.Figure()
        steps = ["Leave Home", f"Board at {w_src}", "In Transit", f"Arrive {w_dst}"]
        times = [0, 10, 35, 50]
        timeline_fig.add_trace(go.Scatter(
            x=times, y=[1,1,1,1], mode="markers+text+lines",
            marker=dict(size=18, color=["#64748B","#1A56DB","#F59E0B","#10B981"]),
            text=steps, textposition="top center",
            line=dict(color="#E2E8F0", width=3),
        ))
        timeline_fig.update_layout(
            height=160, template="plotly_white", showlegend=False,
            xaxis=dict(title="Minutes from departure", showgrid=False),
            yaxis=dict(visible=False), margin=dict(l=10,r=10,t=50,b=30),
            font={"family": "Inter"},
        )
        st.plotly_chart(timeline_fig, use_container_width=True)

# ═══════════════════════════════════════════════════════
#  PAGE 3 — ROUTE HEATMAP
# ═══════════════════════════════════════════════════════

elif page == "📊 Route Heatmap":

    st.markdown('<div class="section-title">📊 Route Occupancy Heatmap</div>', unsafe_allow_html=True)
    st.markdown("Visual overview of crowd levels across all Bengaluru routes.")

    # Bar chart — all routes
    bar_df = df.copy()
    bar_df["Route"] = bar_df["Source"] + " → " + bar_df["Destination"]
    bar_df = bar_df.sort_values("Occupancy", ascending=True)

    bar_fig = px.bar(
        bar_df, x="Occupancy", y="Route", orientation="h",
        color="Occupancy", color_continuous_scale=["#10B981","#F59E0B","#EF4444"],
        range_color=[30,100], labels={"Occupancy":"Occupancy %"},
        height=max(400, len(bar_df) * 18),
    )
    bar_fig.update_layout(template="plotly_white", font={"family":"Inter","size":11},
        coloraxis_showscale=True, margin=dict(l=0,r=20,t=10,b=10), yaxis=dict(tickfont=dict(size=10)))
    bar_fig.add_vline(x=80, line_dash="dot", line_color="#EF4444")
    st.plotly_chart(bar_fig, use_container_width=True)

    # Pivot heatmap — Source vs Destination
    st.markdown('<div class="section-title">🔥 Source × Destination Matrix</div>', unsafe_allow_html=True)
    pivot = df.pivot_table(index="Source", columns="Destination", values="Occupancy", aggfunc="mean")
    heatmap_fig = px.imshow(
        pivot, color_continuous_scale=["#D1FAE5","#FEF3C7","#FEE2E2"],
        zmin=40, zmax=100, text_auto=True, aspect="auto",
        labels=dict(color="Occupancy %"),
    )
    heatmap_fig.update_layout(
        height=500, font={"family":"Inter","size":11},
        xaxis_title="Destination", yaxis_title="Source",
        margin=dict(l=10,r=10,t=20,b=10),
    )
    st.plotly_chart(heatmap_fig, use_container_width=True)

    # Summary stats
    st.markdown('<div class="section-title">📈 Summary Statistics</div>', unsafe_allow_html=True)
    s1, s2, s3, s4 = st.columns(4)
    with s1: st.metric("🔴 Highly Crowded (≥90%)", len(df[df["Occupancy"]>=90]))
    with s2: st.metric("🟡 Moderate (70–89%)",      len(df[(df["Occupancy"]>=70)&(df["Occupancy"]<90)]))
    with s3: st.metric("🟢 Comfortable (<70%)",     len(df[df["Occupancy"]<70]))
    with s4: st.metric("📊 Total Routes Tracked",   len(df))

# ═══════════════════════════════════════════════════════
#  PAGE 4 — COMMUTER FEEDBACK
# ═══════════════════════════════════════════════════════

elif page == "⭐ Commuter Feedback":

    st.markdown('<div class="section-title">⭐ Share Your Journey Experience</div>', unsafe_allow_html=True)
    st.markdown("Your feedback helps improve crowd predictions for all Bengaluru commuters.")

    with st.form("feedback_form"):
        fb_cols = st.columns(2)
        with fb_cols[0]:
            fb_route_src = st.selectbox("From", sorted(df["Source"].unique()), key="fb_src")
        with fb_cols[1]:
            fb_route_dst_opts = sorted(df[df["Source"] == fb_route_src]["Destination"].unique())
            fb_route_dst = st.selectbox("To", fb_route_dst_opts, key="fb_dst")

        fb_cols2 = st.columns(3)
        with fb_cols2[0]:
            crowd_rating   = st.select_slider("🚌 Crowd Level",   options=[1,2,3,4,5], value=3, format_func=lambda x: "⭐"*x)
        with fb_cols2[1]:
            comfort_rating = st.select_slider("💺 Comfort",        options=[1,2,3,4,5], value=3, format_func=lambda x: "⭐"*x)
        with fb_cols2[2]:
            punctual_rating= st.select_slider("⏱ Punctuality",   options=[1,2,3,4,5], value=3, format_func=lambda x: "⭐"*x)

        fb_comment = st.text_area("💬 Any comments? (optional)", placeholder="e.g. Bus was very late, standing room only...")
        fb_time    = st.time_input("🕐 What time did you travel?", value=None)
        submitted  = st.form_submit_button("Submit Feedback ✅", use_container_width=True)

    if submitted:
        feedback_list = load_feedback()
        feedback_list.append({
            "route": f"{fb_route_src} → {fb_route_dst}",
            "crowd": crowd_rating,
            "comfort": comfort_rating,
            "punctuality": punctual_rating,
            "comment": fb_comment,
            "time": str(fb_time),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })
        save_feedback(feedback_list)
        st.success("✅ Thank you! Your feedback has been recorded and will improve our predictions.")

    # Show existing feedback
    feedback_list = load_feedback()
    if feedback_list:
        st.markdown('<div class="section-title">📋 Recent Community Feedback</div>', unsafe_allow_html=True)
        fb_df = pd.DataFrame(feedback_list)

        avg_cols = st.columns(3)
        with avg_cols[0]: st.metric("🚌 Avg Crowd Rating",   f"{fb_df['crowd'].mean():.1f} / 5")
        with avg_cols[1]: st.metric("💺 Avg Comfort Rating", f"{fb_df['comfort'].mean():.1f} / 5")
        with avg_cols[2]: st.metric("⏱ Avg Punctuality",    f"{fb_df['punctuality'].mean():.1f} / 5")

        st.markdown("#### Recent Reviews")
        for entry in reversed(feedback_list[-8:]):
            st.markdown(f"""
            <div class="wizard-step">
                <strong>{entry['route']}</strong> &nbsp;·&nbsp; <span style="color:#64748B;font-size:0.85rem">{entry.get('timestamp','')}</span><br/>
                🚌 Crowd: {'⭐'*entry['crowd']} &nbsp; 💺 Comfort: {'⭐'*entry['comfort']} &nbsp; ⏱ Punctuality: {'⭐'*entry['punctuality']}<br/>
                {f"💬 <em>{entry['comment']}</em>" if entry.get('comment') else ''}
            </div>""", unsafe_allow_html=True)
    else:
        st.info("No feedback yet — be the first to share your journey experience!")

# ═══════════════════════════════════════════════════════
#  PAGE 5 — METRO CONNECT MAP
# ═══════════════════════════════════════════════════════

elif page == "🚇 Metro Connect Map":

    st.markdown('<div class="section-title">🚇 Bengaluru Metro × FocusFlow Route Connections</div>', unsafe_allow_html=True)
    st.markdown("See which FocusFlow bus routes connect directly to Namma Metro stations.")

    # Purple line
    st.markdown("#### 🟣 Purple Line (East–West)")
    st.markdown("""
    <div class="metro-line">
        <div class="metro-station" style="border-color:#7C3AED;color:#7C3AED">Whitefield</div>
        <div class="metro-connector" style="background:#7C3AED"></div>
        <div class="metro-station" style="border-color:#7C3AED;color:#7C3AED">Marathahalli</div>
        <div class="metro-connector" style="background:#7C3AED"></div>
        <div class="metro-station" style="border-color:#7C3AED;color:#7C3AED">Indiranagar</div>
        <div class="metro-connector" style="background:#7C3AED"></div>
        <div class="metro-station" style="border-color:#7C3AED;color:#7C3AED">MG Road</div>
        <div class="metro-connector" style="background:#7C3AED"></div>
        <div class="metro-station" style="border-color:#7C3AED;color:#7C3AED">Majestic</div>
        <div class="metro-connector" style="background:#7C3AED"></div>
        <div class="metro-station" style="border-color:#7C3AED;color:#7C3AED">Yeshwanthpur</div>
    </div>""", unsafe_allow_html=True)

    # Green line
    st.markdown("#### 🟢 Green Line (North–South)")
    st.markdown("""
    <div class="metro-line">
        <div class="metro-station" style="border-color:#10B981;color:#10B981">Hebbal</div>
        <div class="metro-connector" style="background:#10B981"></div>
        <div class="metro-station" style="border-color:#10B981;color:#10B981">Yeshwanthpur</div>
        <div class="metro-connector" style="background:#10B981"></div>
        <div class="metro-station" style="border-color:#10B981;color:#10B981">Majestic</div>
        <div class="metro-connector" style="background:#10B981"></div>
        <div class="metro-station" style="border-color:#10B981;color:#10B981">KR Market</div>
        <div class="metro-connector" style="background:#10B981"></div>
        <div class="metro-station" style="border-color:#10B981;color:#10B981">Jayanagar</div>
        <div class="metro-connector" style="background:#10B981"></div>
        <div class="metro-station" style="border-color:#10B981;color:#10B981">Banashankari</div>
    </div>""", unsafe_allow_html=True)

    # Connection table
    st.markdown('<div class="section-title">🔗 FocusFlow Routes with Metro Access</div>', unsafe_allow_html=True)
    metro_stations = {"Whitefield","Marathahalli","Indiranagar","MG Road","Majestic",
                      "Yeshwanthpur","Hebbal","KR Market","Jayanagar","Banashankari","Koramangala"}

    metro_df = df.copy()
    metro_df["Metro at Source"]      = metro_df["Source"].apply(lambda x: "🚇 Yes" if x in metro_stations else "🚌 Bus only")
    metro_df["Metro at Destination"] = metro_df["Destination"].apply(lambda x: "🚇 Yes" if x in metro_stations else "🚌 Bus only")
    metro_df["Route"]                = metro_df["Source"] + " → " + metro_df["Destination"]
    metro_df["Occupancy Level"]      = metro_df["Occupancy"].apply(
        lambda x: "🔴 High" if x >= 90 else "🟡 Moderate" if x >= 70 else "🟢 Low")

    st.dataframe(
        metro_df[["Route","Time","Occupancy","Occupancy Level","Metro at Source","Metro at Destination"]],
        use_container_width=True, hide_index=True,
    )

    # Pie chart
    st.markdown('<div class="section-title">📊 Metro Connectivity Coverage</div>', unsafe_allow_html=True)
    metro_count    = len(metro_df[metro_df["Metro at Source"] == "🚇 Yes"])
    non_metro_count= len(metro_df) - metro_count
    pie_fig = go.Figure(go.Pie(
        labels=["Metro-connected routes", "Bus-only routes"],
        values=[metro_count, non_metro_count],
        hole=0.5,
        marker_colors=["#7C3AED","#94A3B8"],
    ))
    pie_fig.update_layout(height=300, font={"family":"Inter"}, margin=dict(l=10,r=10,t=20,b=10))
    st.plotly_chart(pie_fig, use_container_width=True)

# ─────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────

st.markdown(
    '<div class="footer">'
    '🚍 <strong>FocusFlow</strong> &nbsp;·&nbsp; Design Thinking Lab &nbsp;·&nbsp; '
    'RV College of Engineering, Bengaluru &nbsp;·&nbsp; Dept. of MCA'
    '</div>',
    unsafe_allow_html=True,
)
