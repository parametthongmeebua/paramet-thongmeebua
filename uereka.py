import streamlit as st
import math
import pandas as pd
import numpy as np

# ─── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="เสาเข็มเยื้องศูนย์ Calculator",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Sarabun:wght@300;400;500;600;700&family=IBM+Plex+Mono:wght@400;600&display=swap');

:root {
    --bg-primary: #0a0f1e;
    --bg-card: #111827;
    --bg-input: #1a2332;
    --accent-orange: #f97316;
    --accent-yellow: #fbbf24;
    --accent-green: #10b981;
    --accent-red: #ef4444;
    --accent-blue: #3b82f6;
    --text-primary: #f1f5f9;
    --text-secondary: #94a3b8;
    --border: #1e3a5f;
    --shadow: 0 4px 24px rgba(0,0,0,0.4);
}

html, body, [class*="css"] {
    font-family: 'Sarabun', sans-serif;
    background-color: var(--bg-primary) !important;
    color: var(--text-primary) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1b2a 0%, #0a0f1e 100%) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] .stMarkdown h1,
[data-testid="stSidebar"] .stMarkdown h2,
[data-testid="stSidebar"] .stMarkdown h3 {
    color: var(--accent-orange) !important;
}

/* Main */
.main .block-container {
    padding: 1.5rem 2rem !important;
    max-width: 1200px;
}

/* Hero Header */
.hero-header {
    background: linear-gradient(135deg, #0d1b2a 0%, #1a2a4a 50%, #0d1b2a 100%);
    border: 1px solid #1e3a5f;
    border-left: 4px solid var(--accent-orange);
    border-radius: 12px;
    padding: 24px 32px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero-header::before {
    content: '';
    position: absolute;
    top: 0; right: 0;
    width: 300px; height: 100%;
    background: radial-gradient(ellipse at right, rgba(249,115,22,0.08) 0%, transparent 70%);
}
.hero-title {
    font-size: 1.8rem;
    font-weight: 700;
    color: var(--text-primary);
    margin: 0 0 4px 0;
    letter-spacing: -0.5px;
}
.hero-sub {
    font-size: 0.95rem;
    color: var(--text-secondary);
    margin: 0;
}
.hero-badge {
    display: inline-block;
    background: rgba(249,115,22,0.15);
    border: 1px solid rgba(249,115,22,0.4);
    color: var(--accent-orange);
    padding: 3px 12px;
    border-radius: 20px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 1px;
    margin-bottom: 10px;
    font-family: 'IBM Plex Mono', monospace;
}

/* Section Headers */
.section-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin: 24px 0 16px 0;
}
.section-title {
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--text-primary);
    margin: 0;
}
.section-line {
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, var(--border), transparent);
}
.step-badge {
    background: var(--accent-orange);
    color: white;
    width: 28px; height: 28px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.8rem;
    font-weight: 700;
    font-family: 'IBM Plex Mono', monospace;
    flex-shrink: 0;
}

/* Cards */
.card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 16px;
}
.card-green { border-left: 3px solid var(--accent-green); }
.card-orange { border-left: 3px solid var(--accent-orange); }
.card-blue { border-left: 3px solid var(--accent-blue); }
.card-red { border-left: 3px solid var(--accent-red); }

/* Result Metric */
.metric-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
    gap: 12px;
    margin: 12px 0;
}
.metric-box {
    background: #0d1b2a;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 14px 18px;
    text-align: center;
}
.metric-label {
    font-size: 0.78rem;
    color: var(--text-secondary);
    margin-bottom: 6px;
    font-family: 'IBM Plex Mono', monospace;
}
.metric-value {
    font-size: 1.5rem;
    font-weight: 700;
    color: var(--accent-yellow);
    font-family: 'IBM Plex Mono', monospace;
}
.metric-unit {
    font-size: 0.75rem;
    color: var(--text-secondary);
}

/* Status Badges */
.status-ok {
    display: inline-block;
    background: rgba(16,185,129,0.15);
    border: 1px solid rgba(16,185,129,0.4);
    color: var(--accent-green);
    padding: 4px 14px;
    border-radius: 20px;
    font-weight: 600;
    font-size: 0.85rem;
}
.status-warn {
    display: inline-block;
    background: rgba(251,191,36,0.15);
    border: 1px solid rgba(251,191,36,0.4);
    color: var(--accent-yellow);
    padding: 4px 14px;
    border-radius: 20px;
    font-weight: 600;
    font-size: 0.85rem;
}
.status-fail {
    display: inline-block;
    background: rgba(239,68,68,0.15);
    border: 1px solid rgba(239,68,68,0.4);
    color: var(--accent-red);
    padding: 4px 14px;
    border-radius: 20px;
    font-weight: 600;
    font-size: 0.85rem;
}

/* Formula Box */
.formula-box {
    background: #0a0f1e;
    border: 1px solid #1e3a5f;
    border-radius: 8px;
    padding: 12px 18px;
    font-family: 'IBM Plex Mono', monospace;
    font-size: 0.88rem;
    color: #7dd3fc;
    margin: 8px 0;
}

/* Tables */
.dataframe {
    font-family: 'IBM Plex Mono', monospace !important;
    font-size: 0.85rem !important;
}

/* Input fields */
.stNumberInput input, .stTextInput input, .stSelectbox select {
    background: var(--bg-input) !important;
    color: var(--text-primary) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    font-family: 'Sarabun', sans-serif !important;
}
.stNumberInput input:focus, .stTextInput input:focus {
    border-color: var(--accent-orange) !important;
    box-shadow: 0 0 0 2px rgba(249,115,22,0.2) !important;
}

/* Buttons */
.stButton button {
    font-family: 'Sarabun', sans-serif !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
    padding: 10px 24px !important;
    transition: all 0.2s !important;
    letter-spacing: 0.3px !important;
}
.stButton button[kind="primary"] {
    background: linear-gradient(135deg, #ea580c, #f97316) !important;
    border: none !important;
    color: white !important;
    box-shadow: 0 4px 14px rgba(249,115,22,0.35) !important;
}
.stButton button[kind="primary"]:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 20px rgba(249,115,22,0.45) !important;
}
.stButton button[kind="secondary"] {
    background: transparent !important;
    border: 1px solid var(--border) !important;
    color: var(--text-secondary) !important;
}
.stButton button[kind="secondary"]:hover {
    border-color: var(--accent-orange) !important;
    color: var(--accent-orange) !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: var(--bg-card) !important;
    border-bottom: 1px solid var(--border) !important;
    gap: 0 !important;
    border-radius: 10px 10px 0 0 !important;
}
.stTabs [data-baseweb="tab"] {
    color: var(--text-secondary) !important;
    font-family: 'Sarabun', sans-serif !important;
    font-weight: 500 !important;
    padding: 12px 20px !important;
}
.stTabs [aria-selected="true"] {
    color: var(--accent-orange) !important;
    border-bottom: 2px solid var(--accent-orange) !important;
    background: transparent !important;
}

/* Info boxes */
.stInfo, .stSuccess, .stWarning, .stError {
    border-radius: 8px !important;
}

/* Divider */
hr { border-color: var(--border) !important; }

/* Slider */
.stSlider [data-baseweb="slider"] div[role="slider"] {
    background: var(--accent-orange) !important;
}

/* Labels */
label, .stMarkdown p {
    color: var(--text-primary) !important;
}
.stMarkdown h1 { color: var(--accent-orange) !important; font-size: 1.4rem !important; }
.stMarkdown h2 { color: var(--text-primary) !important; font-size: 1.15rem !important; }
.stMarkdown h3 { color: var(--accent-yellow) !important; font-size: 1rem !important; }

/* Warning std */
[data-testid="stNotification"] {
    background: rgba(251,191,36,0.1) !important;
    border: 1px solid rgba(251,191,36,0.3) !important;
}
</style>
""", unsafe_allow_html=True)


# ─── Helper Functions ──────────────────────────────────────────────────────────
def render_hero():
    st.markdown("""
    <div class="hero-header">
        <div class="hero-badge">🏗️ GEOTECHNICAL ENGINEERING TOOL v1.0</div>
        <div class="hero-title">ระบบคำนวณเสาเข็มเยื้องศูนย์</div>
        <div class="hero-sub">Eccentric Pile Foundation Analysis · มยผ.1106-64 · Bakhoum (1992)</div>
    </div>
    """, unsafe_allow_html=True)

def section(step, title):
    st.markdown(f"""
    <div class="section-header">
        <div class="step-badge">{step}</div>
        <div class="section-title">{title}</div>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

def formula(text):
    st.markdown(f'<div class="formula-box">{text}</div>', unsafe_allow_html=True)

def metric_grid(metrics):
    """metrics = list of (label, value, unit, color)"""
    html = '<div class="metric-grid">'
    for label, value, unit, color in metrics:
        style = f"color: {color};" if color else ""
        html += f"""
        <div class="metric-box">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="{style}">{value}</div>
            <div class="metric-unit">{unit}</div>
        </div>"""
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def status_badge(ok, ok_text="ผ่าน ✓", warn_text=None, fail_text="เกินกำหนด ✗"):
    if ok:
        return f'<span class="status-ok">{ok_text}</span>'
    elif warn_text:
        return f'<span class="status-warn">{warn_text}</span>'
    else:
        return f'<span class="status-fail">{fail_text}</span>'


# ─── Session State Init ────────────────────────────────────────────────────────
defaults = {
    "calc_mode": "สมมาตร (2 ต้น)",
    "n_piles": 2,
    "pile_spacing_x": 75.0,
    "pile_spacing_y": 0.0,
    "Q_total": 50.0,
    "safe_load": 40.0,
    "piles_data": [
        {"pile": "Pile 1", "ex": -37.5, "ey": 5.0},
        {"pile": "Pile 2", "ex": 44.5,  "ey": -10.0},
    ],
    "computed": False,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v


# ─── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ การตั้งค่า")
    st.markdown("---")

    st.markdown("### 📐 ข้อกำหนด มยผ.1106-64")
    st.markdown("""
    <div class="card card-orange" style="font-size:0.85rem;">
    🔸 <b>เสาเข็ม 1–2 ต้น</b><br>&nbsp;&nbsp;ยอมให้เยื้องศูนย์ ≤ <b>50 มม.</b><br><br>
    🔸 <b>เสาเข็ม ≥ 3 ต้น</b><br>&nbsp;&nbsp;ยอมให้เยื้องศูนย์ ≤ <b>75 มม.</b>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📏 ระยะห่างเสาเข็ม")
    st.markdown("""
    <div class="formula-box" style="font-size:0.82rem;">
    S ≥ 3 × ขนาดเสาเข็ม
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📚 อ้างอิง")
    st.markdown("""
    <div style="font-size:0.8rem; color:#94a3b8;">
    • มยผ.1106-64<br>
    • Bakhoum, G.M. (1992)<br>
    • รศ.ดร.อิทธิพล มีผล<br>
    &nbsp;&nbsp;ภาควิชาครุศาสตร์โยธา มจพ.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style="font-size:0.75rem; color:#475569; text-align:center;">
    Pile Foundation Calculator<br>
    สำหรับวิศวกรโยธา
    </div>
    """, unsafe_allow_html=True)


# ─── Main Content ──────────────────────────────────────────────────────────────
render_hero()

tab1, tab2, tab3 = st.tabs([
    "  📊 คำนวณเสาเข็มเยื้องศูนย์  ",
    "  📐 ออกแบบฐานราก  ",
    "  📋 ตรวจสอบน้ำหนักบรรทุก  "
])


# ══════════════════════════════════════════════════════════════════════════════
# TAB 1 – Eccentric Pile Calculation
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    col_input, col_result = st.columns([1, 1.1], gap="large")

    # ── LEFT: INPUTS ──────────────────────────────────────────────────────────
    with col_input:
        section("①", "ข้อมูลพื้นฐาน")
        st.markdown('<div class="card card-blue">', unsafe_allow_html=True)

        c1, c2 = st.columns(2)
        with c1:
            mode = st.selectbox(
                "รูปแบบการเยื้องศูนย์",
                ["สมมาตร (2 ต้น)", "ไม่สมมาตร (≥3 ต้น)"],
                key="calc_mode_sel",
                help="เลือกตามจำนวนและรูปแบบการเยื้องศูนย์ของเสาเข็ม"
            )
        with c2:
            n = st.number_input(
                "จำนวนเสาเข็ม (ต้น)",
                min_value=1, max_value=12, value=2, step=1, key="n_piles_in"
            )
        Q = st.number_input(
            "น้ำหนักกระทำต่อฐานราก Q (ตัน)",
            min_value=0.1, max_value=9999.0, value=50.0, step=1.0, key="Q_in",
            help="น้ำหนักรวมที่กระทำบนฐานราก"
        )
        safe = st.number_input(
            "น้ำหนักปลอดภัยต่อเสาเข็ม 1 ต้น (ตัน)",
            min_value=1.0, max_value=9999.0, value=40.0, step=1.0, key="safe_in"
        )
        st.markdown('</div>', unsafe_allow_html=True)

        section("②", "ข้อมูลการเยื้องศูนย์ของเสาเข็ม")
        st.markdown("""
        <div style="font-size:0.82rem; color:#94a3b8; margin-bottom:8px;">
        ⚠️ ระยะเยื้องศูนย์ <b>ex</b> = ระยะจากแกน X (cm) &nbsp;|&nbsp; 
        <b>ey</b> = ระยะจากแกน Y (cm) — บวก(+) คือเยื้องออก
        </div>
        """, unsafe_allow_html=True)

        pile_data = []
        for i in range(int(n)):
            ex_def = [-37.5, 44.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
            ey_def = [5.0, -10.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

            st.markdown(f'<div class="card" style="padding:14px 18px; margin-bottom:8px;">', unsafe_allow_html=True)
            st.markdown(f"**Pile {i+1}**")
            ca, cb = st.columns(2)
            with ca:
                ex_val = st.number_input(
                    f"eₓ (cm) — ระยะเยื้อง X",
                    value=ex_def[i], step=0.1, format="%.2f",
                    key=f"ex_{i}"
                )
            with cb:
                ey_val = st.number_input(
                    f"e_y (cm) — ระยะเยื้อง Y",
                    value=ey_def[i], step=0.1, format="%.2f",
                    key=f"ey_{i}"
                )
            pile_data.append({"pile": f"Pile {i+1}", "ex": ex_val, "ey": ey_val})
            st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("---")
        c_calc, c_clear = st.columns(2)
        with c_calc:
            btn_calc = st.button("🔢 คำนวณ", type="primary", use_container_width=True)
        with c_clear:
            btn_clear = st.button("🗑️ ล้างค่า", type="secondary", use_container_width=True)

        if btn_clear:
            for key in list(st.session_state.keys()):
                if key not in ["calc_mode", "n_piles", "Q_total", "safe_load", "piles_data", "computed"]:
                    del st.session_state[key]
            st.session_state["computed"] = False
            st.rerun()

    # ── RIGHT: RESULTS ────────────────────────────────────────────────────────
    with col_result:
        section("③", "ผลการคำนวณ")

        if btn_calc or st.session_state.get("computed"):
            if btn_calc:
                st.session_state["computed"] = True
                st.session_state["last_mode"] = mode
                st.session_state["last_n"] = n
                st.session_state["last_Q"] = Q
                st.session_state["last_safe"] = safe
                st.session_state["last_piles"] = pile_data.copy()

            # Load saved state
            mode = st.session_state.get("last_mode", mode)
            n = st.session_state.get("last_n", n)
            Q = st.session_state.get("last_Q", Q)
            safe = st.session_state.get("last_safe", safe)
            pile_data = st.session_state.get("last_piles", pile_data)

            # ── STEP 1: Centroid ─────────────────────────────
            ex_list = [p["ex"] for p in pile_data]
            ey_list = [p["ey"] for p in pile_data]

            X_bar = sum(ex_list) / n
            Y_bar = sum(ey_list) / n

            # ── STEP 2: Eccentricity Check ───────────────────
            limit_mm = 50 if n <= 2 else 75
            exceed_any = any(abs(p["ex"]) > limit_mm/10 or abs(p["ey"]) > limit_mm/10
                             for p in pile_data)

            st.markdown('<div class="card card-green">', unsafe_allow_html=True)
            st.markdown("**จุด Centroid ใหม่ของกลุ่มเสาเข็ม**")
            metric_grid([
                ("X̄ (Centroid X)", f"{X_bar:+.3f}", "cm", "#fbbf24"),
                ("Ȳ (Centroid Y)", f"{Y_bar:+.3f}", "cm", "#fbbf24"),
            ])

            limit_ok = all(
                abs(p["ex"] - X_bar * 0) <= limit_mm / 10 and
                abs(p["ey"] - Y_bar * 0) <= limit_mm / 10
                for p in pile_data
            )
            st.markdown(f"""
            <div style="margin-top:10px;">
                <span style="font-size:0.85rem; color:#94a3b8;">ข้อกำหนด มยผ.1106-64 เยื้องศูนย์ ≤ {limit_mm} มม. : </span>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # ── STEP 3: Moments ──────────────────────────────
            Mx = Q * abs(Y_bar)   # ton-cm
            My = Q * abs(X_bar)   # ton-cm

            st.markdown('<div class="card card-orange">', unsafe_allow_html=True)
            st.markdown("**โมเมนต์จากการเยื้องศูนย์**")
            formula("Mₓ = Q × |Ȳ|  |  M_y = Q × |X̄|")
            metric_grid([
                ("Mₓ", f"{Mx:.2f}", "ton·cm", "#f97316"),
                ("M_y", f"{My:.2f}", "ton·cm", "#f97316"),
                ("Mₓ", f"{Mx/100:.4f}", "ton·m", "#fb923c"),
                ("M_y", f"{My/100:.4f}", "ton·m", "#fb923c"),
            ])
            st.markdown('</div>', unsafe_allow_html=True)

            # ── STEP 4: New Coordinates ──────────────────────
            new_coords = []
            for p in pile_data:
                nx = p["ex"] - X_bar
                ny = p["ey"] - Y_bar
                new_coords.append({
                    "เสาเข็ม": p["pile"],
                    "eₓ เดิม (cm)": round(p["ex"], 3),
                    "e_y เดิม (cm)": round(p["ey"], 3),
                    "x ใหม่ (cm)": round(nx, 3),
                    "y ใหม่ (cm)": round(ny, 3),
                    "x²": round(nx**2, 3),
                    "y²": round(ny**2, 3),
                    "xy": round(nx * ny, 3),
                })

            section("④", "พิกัดเสาเข็มใหม่ (จาก Centroid ใหม่)")
            df_coords = pd.DataFrame(new_coords)
            st.dataframe(df_coords, use_container_width=True, hide_index=True)

            # Sums
            sum_x2 = sum(c["x²"] for c in new_coords)
            sum_y2 = sum(c["y²"] for c in new_coords)
            sum_xy = sum(c["xy"] for c in new_coords)

            st.markdown(f"""
            <div class="formula-box">
            Σx² = {sum_x2:.3f} cm² &nbsp;|&nbsp; Σy² = {sum_y2:.3f} cm² &nbsp;|&nbsp; Σxy = {sum_xy:.3f} cm²
            </div>
            """, unsafe_allow_html=True)

            # ── STEP 5: Pile Forces ──────────────────────────
            section("⑤", "แรงปฏิกิริยาเสาเข็ม")
            results = []
            denom_symm = sum_x2 * sum_y2 - sum_xy**2

            if mode == "สมมาตร (2 ต้น)":
                formula("Pᵢ = (Q/n) + (M_y·x / Σx²) + (Mₓ·y / Σy²)")
                for c in new_coords:
                    x_i = c["x ใหม่ (cm)"]
                    y_i = c["y ใหม่ (cm)"]
                    denom_x = sum_x2 if sum_x2 != 0 else 1e-9
                    denom_y = sum_y2 if sum_y2 != 0 else 1e-9
                    Pi = (Q / n) + (My * x_i / denom_x) + (Mx * y_i / denom_y)
                    results.append({
                        "เสาเข็ม": c["เสาเข็ม"],
                        "x (cm)": round(x_i, 3),
                        "y (cm)": round(y_i, 3),
                        "Pᵢ (ตัน)": round(Pi, 3),
                        "สถานะ": "✅ ปลอดภัย" if Pi <= safe else "⚠️ เกิน!" if Pi <= safe*1.1 else "❌ เกินมาก!",
                    })
            else:
                formula("Pᵢ = (Q/n) ± (m·x) ± (n·y)")
                formula("m = (M_y·Σy² − Mₓ·Σxy) / (Σx²·Σy² − (Σxy)²)")
                formula("n = (Mₓ·Σx² − M_y·Σxy) / (Σx²·Σy² − (Σxy)²)")

                if abs(denom_symm) < 1e-9:
                    m_val = My / sum_x2 if sum_x2 != 0 else 0
                    n_val = Mx / sum_y2 if sum_y2 != 0 else 0
                else:
                    m_val = (My * sum_y2 - Mx * sum_xy) / denom_symm
                    n_val = (Mx * sum_x2 - My * sum_xy) / denom_symm

                st.markdown(f"""
                <div class="formula-box">
                m = {m_val:.6f} &nbsp;|&nbsp; n = {n_val:.6f}
                </div>
                """, unsafe_allow_html=True)

                for c in new_coords:
                    x_i = c["x ใหม่ (cm)"]
                    y_i = c["y ใหม่ (cm)"]
                    Pi = (Q / n) + (m_val * x_i) + (n_val * y_i)
                    results.append({
                        "เสาเข็ม": c["เสาเข็ม"],
                        "x (cm)": round(x_i, 3),
                        "y (cm)": round(y_i, 3),
                        "Pᵢ (ตัน)": round(Pi, 3),
                        "สถานะ": "✅ ปลอดภัย" if Pi <= safe else "⚠️ เกิน!" if Pi <= safe*1.1 else "❌ เกินมาก!",
                    })

            df_results = pd.DataFrame(results)
            st.dataframe(df_results, use_container_width=True, hide_index=True)

            # Summary
            max_pile = max(results, key=lambda r: r["Pᵢ (ตัน)"])
            min_pile = min(results, key=lambda r: r["Pᵢ (ตัน)"])
            sum_P = sum(r["Pᵢ (ตัน)"] for r in results)

            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("**สรุปผล**")
            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("แรงสูงสุด", f"{max_pile['Pᵢ (ตัน)']:.2f} ตัน", delta=f"{max_pile['เสาเข็ม']}")
            with c2:
                st.metric("แรงต่ำสุด", f"{min_pile['Pᵢ (ตัน)']:.2f} ตัน", delta=f"{min_pile['เสาเข็ม']}")
            with c3:
                st.metric("ผลรวม Σ", f"{sum_P:.2f} ตัน")

            over = max_pile["Pᵢ (ตัน)"] > safe
            if over:
                st.warning(f"⚠️ **{max_pile['เสาเข็ม']}** รับแรง {max_pile['Pᵢ (ตัน)']:.2f} ตัน เกินน้ำหนักปลอดภัย {safe:.1f} ตัน")
            else:
                st.success(f"✅ เสาเข็มทุกต้นรับแรงได้ภายในขีดจำกัด ({safe:.1f} ตัน/ต้น)")
            st.markdown('</div>', unsafe_allow_html=True)

        else:
            st.markdown("""
            <div style="text-align:center; padding:60px 20px; color:#475569;">
                <div style="font-size:3rem; margin-bottom:16px;">📊</div>
                <div style="font-size:1rem; color:#64748b;">กรอกข้อมูลด้านซ้าย แล้วกดปุ่ม <b>คำนวณ</b></div>
                <div style="font-size:0.85rem; color:#475569; margin-top:8px;">ผลการคำนวณจะแสดงที่นี่</div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 2 – Foundation Design
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("### 📐 การประมาณขนาดฐานราก")
    st.markdown("""
    <div style="font-size:0.88rem; color:#94a3b8; margin-bottom:20px;">
    อ้างอิงสัดส่วนขนาดฐานรากจากจำนวนเสาเข็มและขนาดเสาเข็ม (Dp)
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown('<div class="card card-blue">', unsafe_allow_html=True)
        n_design = st.selectbox("จำนวนเสาเข็ม", [1, 2, 3, 4, 5, 6], index=1)
        Dp = st.number_input("ขนาดเสาเข็ม Dp (cm)", min_value=10.0, max_value=200.0, value=30.0, step=5.0,
                              help="ด้าน/ศก. ของเสาเข็ม")
        pile_type = st.selectbox("ประเภทเสาเข็ม", ["เสาเข็มตอก (I-Section)", "เสาเข็มเจาะกลม", "เสาเข็มเจาะสี่เหลี่ยม"])
        btn_design = st.button("📐 คำนวณขนาดฐานราก", type="primary", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        if btn_design:
            st.markdown('<div class="card card-green">', unsafe_allow_html=True)
            st.markdown("**ขนาดฐานรากที่แนะนำ**")

            if n_design == 1:
                W = round((2 + 3) / 2 * Dp, 1)
                H = W
                info = f"ฐานราก: {W:.0f} × {H:.0f} cm"
            elif n_design == 2:
                # pile spacing S = 3Dp, edge = 1–1.5Dp
                S = 3 * Dp
                edge = 1.25 * Dp
                W = S + 2 * edge
                H = 2 * 1.25 * Dp
                info = f"ฐานราก: {W:.0f} × {H:.0f} cm (S={S:.0f} cm)"
            elif n_design == 3:
                S = 3 * Dp
                edge = 1.25 * Dp
                W = S + 2 * edge
                H = 0.87 * S + 2 * edge
                info = f"ฐานราก (สามเหลี่ยม): ≈ {W:.0f} × {H:.0f} cm"
            elif n_design == 4:
                S = 3 * Dp
                edge = 1.25 * Dp
                W = S + 2 * edge
                H = W
                info = f"ฐานราก: {W:.0f} × {H:.0f} cm (S={S:.0f} cm)"
            elif n_design == 5:
                S = 3 * Dp
                edge = 1.25 * Dp
                W = 1.41 * S + 2 * edge
                H = W
                info = f"ฐานราก (quincunx): ≈ {W:.0f} × {H:.0f} cm"
            else:
                S = 3 * Dp
                edge = 1.25 * Dp
                W = 2 * S + 2 * edge
                H = S + 2 * edge
                info = f"ฐานราก (3×2): {W:.0f} × {H:.0f} cm"

            S_actual = 3 * Dp
            metric_grid([
                ("ระยะห่าง S", f"{S_actual:.0f}", "cm", "#10b981"),
                ("กว้าง B", f"{W:.0f}", "cm", "#fbbf24"),
                ("ยาว L", f"{H:.0f}", "cm", "#fbbf24"),
                ("ขอบ Edge", f"{1.25*Dp:.0f}", "cm", "#3b82f6"),
            ])
            st.markdown(f"""
            <div class="formula-box" style="margin-top:10px;">
            📌 S = 3×Dp = {S_actual:.0f} cm<br>
            📌 Edge = 1–1.5×Dp = {1.25*Dp:.0f} cm<br>
            📌 {info}
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

            # Eccentricity limit reminder
            limit = 50 if n_design <= 2 else 75
            st.info(f"📋 ข้อกำหนด มยผ.1106-64: เสาเข็ม {n_design} ต้น — เยื้องศูนย์ได้ไม่เกิน **{limit} มม.**")
        else:
            st.markdown("""
            <div style="text-align:center; padding:40px; color:#475569;">
                <div style="font-size:2rem;">📐</div>
                <div style="font-size:0.9rem; margin-top:8px;">กดปุ่มเพื่อคำนวณขนาดฐานราก</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### 🔩 ขนาดเสาเข็มเจาะระบบแห้ง (Dry Process)")
    cols = st.columns(4)
    sizes = [("35 ซม.", "≤30 ม.", "< 60 ซม.", "RB6"), ("40 ซม.", "≤30 ม.", "< 60 ซม.", "RB6"),
             ("50 ซม.", "≤30 ม.", "≥ 60 ซม.", "RB9"), ("60 ซม.", "≤30 ม.", "≥ 60 ซม.", "RB9")]
    for col, (size, depth, rb_note, rb) in zip(cols, sizes):
        with col:
            st.markdown(f"""
            <div class="card" style="text-align:center; padding:16px;">
                <div style="font-size:1.3rem; font-weight:700; color:#fbbf24;">Ø{size}</div>
                <div style="font-size:0.78rem; color:#94a3b8; margin-top:6px;">ลึกสูงสุด {depth}</div>
                <div style="font-size:0.78rem; color:#7dd3fc; margin-top:4px;">เหล็กปลอก {rb} ({rb_note})</div>
            </div>
            """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# TAB 3 – Load Check
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("### 📋 ตรวจสอบน้ำหนักบรรทุกเสาเข็ม")
    st.markdown("""
    <div style="font-size:0.88rem; color:#94a3b8; margin-bottom:20px;">
    ตรวจสอบว่าเสาเข็มรับน้ำหนักได้เพียงพอ และตรวจสอบการเยื้องศูนย์ตามมาตรฐาน มยผ.1106-64
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="card card-blue">', unsafe_allow_html=True)
        st.markdown("#### ข้อมูลการรับน้ำหนัก")
        n_chk = st.number_input("จำนวนเสาเข็ม", min_value=1, max_value=20, value=4, key="n_chk")
        Q_chk = st.number_input("น้ำหนักรวม Q (ตัน)", min_value=0.1, value=150.0, key="Q_chk")
        safe_chk = st.number_input("น้ำหนักปลอดภัย/ต้น (ตัน)", min_value=1.0, value=40.0, key="safe_chk")

        st.markdown("#### การเยื้องศูนย์ (สูงสุด)")
        ex_max = st.number_input("ระยะเยื้องสูงสุด eₓ (cm)", min_value=0.0, value=3.5, key="ex_max_chk")
        ey_max = st.number_input("ระยะเยื้องสูงสุด e_y (cm)", min_value=0.0, value=2.5, key="ey_max_chk")

        btn_chk = st.button("✅ ตรวจสอบ", type="primary", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        if btn_chk:
            st.markdown('<div class="card">', unsafe_allow_html=True)
            st.markdown("#### ผลการตรวจสอบ")

            # Basic load
            avg_load = Q_chk / n_chk
            cap_ok = avg_load <= safe_chk

            # Eccentricity
            limit_mm = 50 if n_chk <= 2 else 75
            limit_cm = limit_mm / 10
            ex_ok = ex_max <= limit_cm
            ey_ok = ey_max <= limit_cm

            # Capacity check (estimate with moment)
            # assume moments from eccentricity
            Mx_est = Q_chk * ey_max
            My_est = Q_chk * ex_max

            rows = [
                ("น้ำหนักเฉลี่ยต่อเสาเข็ม", f"{avg_load:.2f} ตัน", cap_ok),
                (f"ระยะเยื้อง eₓ ≤ {limit_mm} มม.", f"{ex_max*10:.1f} มม.", ex_ok),
                (f"ระยะเยื้อง e_y ≤ {limit_mm} มม.", f"{ey_max*10:.1f} มม.", ey_ok),
            ]

            for label, val, ok in rows:
                badge = "✅ ผ่าน" if ok else "❌ ไม่ผ่าน"
                color = "#10b981" if ok else "#ef4444"
                st.markdown(f"""
                <div style="display:flex; justify-content:space-between; align-items:center;
                            padding:10px 14px; background:#0d1b2a; border-radius:8px; margin-bottom:8px;
                            border-left: 3px solid {color};">
                    <div style="font-size:0.88rem;">{label}</div>
                    <div style="display:flex; gap:12px; align-items:center;">
                        <span style="font-family:monospace; color:#fbbf24; font-size:0.9rem;">{val}</span>
                        <span style="color:{color}; font-weight:600; font-size:0.82rem;">{badge}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"""
            <div class="formula-box" style="margin-top:12px;">
            Mₓ (ประเมิน) = {Mx_est:.1f} ton·cm = {Mx_est/100:.3f} ton·m<br>
            M_y (ประเมิน) = {My_est:.1f} ton·cm = {My_est/100:.3f} ton·m
            </div>
            """, unsafe_allow_html=True)

            all_ok = cap_ok and ex_ok and ey_ok
            if all_ok:
                st.success("✅ **ผ่านทุกเงื่อนไข** — ฐานรากปลอดภัย")
            else:
                st.error("❌ **ไม่ผ่านบางเงื่อนไข** — ต้องทบทวนการออกแบบ")

            st.markdown('</div>', unsafe_allow_html=True)

            # Reference table
            st.markdown("---")
            st.markdown("#### 📊 เปรียบเทียบขีดจำกัดการเยื้องศูนย์")
            df_limit = pd.DataFrame([
                {"จำนวนเสาเข็ม": "1–2 ต้น", "ขีดจำกัด (มม.)": 50, "ขีดจำกัด (ซม.)": 5.0, "มาตรฐาน": "มยผ.1106-64"},
                {"จำนวนเสาเข็ม": "≥3 ต้น", "ขีดจำกัด (มม.)": 75, "ขีดจำกัด (ซม.)": 7.5, "มาตรฐาน": "มยผ.1106-64"},
            ])
            st.dataframe(df_limit, use_container_width=True, hide_index=True)
        else:
            st.markdown("""
            <div style="text-align:center; padding:60px; color:#475569;">
                <div style="font-size:2.5rem;">📋</div>
                <div style="margin-top:12px; font-size:0.9rem;">กรอกข้อมูลและกดตรวจสอบ</div>
            </div>
            """, unsafe_allow_html=True)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center; font-size:0.78rem; color:#475569; padding:12px 0;">
    🏗️ Pile Foundation Calculator &nbsp;|&nbsp; 
    อ้างอิง: มยผ.1106-64 · Bakhoum (1992) &nbsp;|&nbsp;
    รศ.ดร.อิทธิพล มีผล ภาควิชาครุศาสตร์โยธา มจพ. &nbsp;|&nbsp;
    <span style="color:#f97316;">สำหรับใช้ประกอบการเรียนการสอนและงานวิศวกรรม</span>
</div>
""", unsafe_allow_html=True)
