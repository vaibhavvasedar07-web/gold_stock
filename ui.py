import pandas as pd
import requests
import streamlit as st

API = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="XAU // NEXUS — Gold Predictor",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Modern Fintech / Trading Terminal CSS
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@500;600;700&family=Space+Grotesk:wght@600;700&display=swap');

    /* Clean dark obsidian base with subtle ambient radial glow */
    .stApp {
        background-color: #080b10;
        background-image:
            radial-gradient(circle at 12% 10%, rgba(0, 212, 255, 0.07) 0%, transparent 42%),
            radial-gradient(circle at 88% 85%, rgba(0, 255, 136, 0.06) 0%, transparent 42%);
        color: #e6edf3;
        font-family: 'Inter', sans-serif;
    }

    /* Hide default Streamlit chrome */
    #MainMenu, footer, header {
        visibility: hidden;
    }

    .block-container {
        padding-top: 1.75rem;
        padding-bottom: 2rem;
        max-width: 1380px;
    }

    /* Top Header Bar */
    .terminal-header {
        display: flex;
        align-items: baseline;
        justify-content: space-between;
        padding-bottom: 1rem;
        margin-bottom: 1.5rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    }

    .brand-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.75rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: #f0f6fc;
    }

    .brand-accent {
        color: #00d4ff;
    }

    .brand-sub {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.8rem;
        color: #8b949e;
        letter-spacing: 0.04em;
        text-transform: uppercase;
    }

    /* Matte Slate Form Card */
    [data-testid="stForm"] {
        background-color: #0d1117;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        padding: 1.5rem;
    }

    .panel-label {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 0.9rem;
        font-weight: 600;
        color: #c9d1d9;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 0.85rem;
    }

    /* Inputs */
    .stNumberInput label, .stSlider label {
        font-family: 'Inter', sans-serif !important;
        font-size: 0.8rem !important;
        font-weight: 500 !important;
        color: #8b949e !important;
    }

    .stNumberInput input {
        background-color: #080b10 !important;
        color: #f0f6fc !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 8px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.95rem !important;
    }

    .stNumberInput input:focus {
        border-color: #00d4ff !important;
    }

    /* Crisp Accent Submit Button */
    div.stFormSubmitButton > button {
        width: 100%;
        background: linear-gradient(90deg, #00d4ff, #00ff88);
        color: #041016 !important;
        font-family: 'Space Grotesk', sans-serif !important;
        font-weight: 700 !important;
        font-size: 0.95rem !important;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        border: none !important;
        border-radius: 9px !important;
        padding: 0.7rem 1.25rem !important;
        margin-top: 0.75rem;
        transition: opacity 0.2s ease, transform 0.15s ease;
    }

    div.stFormSubmitButton > button:hover {
        opacity: 0.92;
        transform: translateY(-1px);
    }

    /* KPI Card */
    .kpi-card {
        background-color: #0d1117;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1.15rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 1rem;
    }

    .kpi-label {
        font-family: 'Inter', sans-serif;
        font-size: 0.78rem;
        font-weight: 600;
        color: #8b949e;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-bottom: 0.25rem;
    }

    .kpi-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.4rem;
        font-weight: 700;
        color: #f0f6fc;
        line-height: 1.1;
    }

    .kpi-placeholder {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.05rem;
        color: #6e7681;
    }

    /* Trader Signal Badges */
    .signal-wrap {
        text-align: right;
    }

    .signal-badge {
        display: inline-block;
        padding: 0.3rem 0.75rem;
        border-radius: 999px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        margin-bottom: 0.35rem;
    }

    .badge-bullish {
        background-color: rgba(0, 255, 136, 0.12);
        color: #00ff88;
        border: 1px solid rgba(0, 255, 136, 0.3);
    }

    .badge-bearish {
        background-color: rgba(255, 77, 94, 0.12);
        color: #ff4d5e;
        border: 1px solid rgba(255, 77, 94, 0.3);
    }

    .badge-neutral {
        background-color: rgba(139, 148, 158, 0.15);
        color: #c9d1d9;
        border: 1px solid rgba(139, 148, 158, 0.3);
    }

    .delta-text {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.95rem;
        font-weight: 600;
    }

    .delta-up { color: #00ff88; }
    .delta-down { color: #ff4d5e; }
    .delta-flat { color: #8b949e; }

    /* Chart Container Card */
    .chart-card-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 0.4rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header Bar
st.markdown(
    """
    <div class="terminal-header">
        <div>
            <span class="brand-title">XAU <span class="brand-accent">//</span> NEXUS</span>
        </div>
        <div class="brand-sub">Gold Spot (XAU/USD) Forecast Terminal</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Side-by-Side Dashboard Layout
left_col, right_col = st.columns([1.05, 2.15], gap="large")

with left_col:
    st.markdown('<div class="panel-label">Market Inputs</div>', unsafe_allow_html=True)
    with st.form("predict_form"):
        c1, c2 = st.columns(2)
        with c1:
            open_price = st.number_input("Open ($)", min_value=1.0, value=2027.40, step=0.10, format="%.2f")
            high_price = st.number_input("High ($)", min_value=1.0, value=2041.90, step=0.10, format="%.2f")
        with c2:
            low_price = st.number_input("Low ($)", min_value=1.0, value=2022.20, step=0.10, format="%.2f")
            volume = st.number_input("Volume", min_value=0.0, value=166078.0, step=100.0, format="%.0f")

        submitted = st.form_submit_button("Run XAU Forecast")

    if submitted:
        st.session_state.pop("prediction", None)
        try:
            with st.spinner("Calculating forecast..."):
                response = requests.post(
                    API + "/predict",
                    json={
                        "Open": open_price,
                        "High": high_price,
                        "Low": low_price,
                        "Volume": volume,
                    },
                    timeout=15,
                )
                response.raise_for_status()
                st.session_state["prediction"] = {
                    "predicted_close": float(response.json()["predicted_close"]),
                    "open": float(open_price),
                }
        except requests.RequestException:
            st.error("API Offline — start FastAPI with: python -m uvicorn main:app --reload")

with right_col:
    # Prediction KPI Card with Bullish / Bearish Delta Badge
    if "prediction" in st.session_state:
        pred = st.session_state["prediction"]["predicted_close"]
        ref_open = st.session_state["prediction"]["open"]
        diff = pred - ref_open
        pct = (diff / ref_open) * 100 if ref_open > 0 else 0.0

        if diff > 0.01:
            badge_cls, badge_txt, delta_cls, sign = "badge-bullish", "BULLISH", "delta-up", "+"
        elif diff < -0.01:
            badge_cls, badge_txt, delta_cls, sign = "badge-bearish", "BEARISH", "delta-down", ""
        else:
            badge_cls, badge_txt, delta_cls, sign = "badge-neutral", "NEUTRAL", "delta-flat", ""

        st.markdown(
            f"""
            <div class="kpi-card">
                <div>
                    <div class="kpi-label">Predicted XAU/USD Close</div>
                    <div class="kpi-value">${pred:,.2f}</div>
                </div>
                <div class="signal-wrap">
                    <div class="signal-badge {badge_cls}">{badge_txt}</div>
                    <div class="delta-text {delta_cls}">{sign}${diff:,.2f} ({sign}{pct:.2f}%) vs Open</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="kpi-card">
                <div>
                    <div class="kpi-label">Predicted XAU/USD Close</div>
                    <div class="kpi-placeholder">Enter OHLCV inputs and click Run XAU Forecast</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Historical Price Chart + Horizon Slider
    st.markdown('<div class="panel-label">Price History</div>', unsafe_allow_html=True)
    days = st.slider("Time Horizon (Days)", min_value=30, max_value=500, value=120, step=10)

    try:
        hist_resp = requests.get(f"{API}/history?limit={days}", timeout=15)
        hist_resp.raise_for_status()
        hist_df = pd.DataFrame(hist_resp.json())
        hist_df["Date"] = pd.to_datetime(hist_df["Date"])
        chart_df = hist_df.set_index("Date")[["Close"]].copy()

        if "prediction" in st.session_state:
            next_date = chart_df.index.max() + pd.Timedelta(days=1)
            chart_df.loc[next_date, "Predicted Close"] = st.session_state["prediction"]["predicted_close"]

        st.line_chart(
            chart_df,
            color=["#00d4ff", "#00ff88"] if "Predicted Close" in chart_df.columns else ["#00d4ff"],
            height=340,
        )
    except requests.RequestException:
        st.warning("Historical data offline — make sure FastAPI is running on http://127.0.0.1:8000.")