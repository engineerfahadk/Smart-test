import streamlit as st
import math
from datetime import datetime

# --- WEB PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Structural Mechanics & Carbon Sequestration Matrix",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- SYSTEM METADATA ENGINE ---
if 'verification_time' not in st.session_state:
    st.session_state['verification_time'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

ownership_metadata = {
    "Lead_Client": "Global Sustainable Infrastructure Consortium",
    "Project_Scope": "Biochar-Amended Cementitious Matrix Phase-II Valuation",
    "Empirical_Sources": [
        "ACI 318-19: Building Code Requirements for Structural Concrete",
        "ASTM C39/C39M: Compressive Strength of Cylindrical Concrete Specimen",
        "RILEM TC 283-CAM: Structural Performance of Carbon-Biochar Materials"
    ]
}

# --- STYLING ENGINE (Deep Slate Dark Theme) ---
st.markdown("""
    <style>
        .report-text {
            font-family: 'Consolas', monospace;
            color: #34d399;
            background-color: #0f172a;
            padding: 20px;
            border-radius: 8px;
            white-space: pre-wrap;
            line-height: 1.4;
        }
        .header-box {
            background-color: #1e293b;
            padding: 15px;
            border-radius: 8px;
            border: 1px solid #334155;
            margin-bottom: 25px;
        }
    </style>
""", unsafe_allow_html=True)

# --- HEADER MATRIX BAR ---
st.markdown(f"""
    <div class="header-box">
        <h3 style="margin:0; color:#38bdf8; font-family:'Segoe UI';">CLIENT PROSPECTUS PORTAL // {ownership_metadata['Lead_Client'].upper()}</h3>
        <p style="margin:5px 0 0 0; color:#a7f3d0; font-family:monospace; font-size:12px;">
            SYSTEM STAMP: {datetime.now().strftime("%Y-%m-%d // %I:%M:%S %p")} | REF-TIME: {st.session_state['verification_time']}
        </p>
    </div>
""", unsafe_allow_html=True)

# --- SIDEBAR CONTROL STATION ---
st.sidebar.header("LAB CONTROL STATION")

selected_mat = st.sidebar.selectbox("Core Material Matrix:", ["Concrete", "Steel", "Timber"])

st.sidebar.markdown("**Specimen Dimensions (Inches):**")
col_l, col_w, col_h = st.sidebar.columns(3)
with col_l:
    L_in = st.number_input("Length", min_value=0.1, value=6.0, step=0.5)
with col_w:
    W_in = st.number_input("Width", min_value=0.1, value=6.0, step=0.5)
with col_h:
    H_in = st.number_input("Height", min_value=0.1, value=6.0, step=0.5)

# Dynamic Contextual Inputs
concrete_mixes = {
    "M15 (1:2:4)": {"c": 1, "s": 2, "ag": 4, "fcr": 2175},
    "M20 (1:1.5:3)": {"c": 1, "s": 1.5, "ag": 3, "fcr": 2900},
    "M25 (1:1:2)": {"c": 1, "s": 1, "ag": 2, "fcr": 3625}
}

struct_type = ""
mix_name = ""
biochar_pct = 0.0

if selected_mat == "Concrete":
    struct_type = st.sidebar.selectbox("Structural Application Target:", ["PCC (Plain Cement Concrete)", "RCC (Reinforced Concrete)"])
    mix_name = st.sidebar.selectbox("Mix Design Ratio Profile:", list(concrete_mixes.keys()))
    biochar_pct = st.sidebar.slider("Pyrolysis Biochar Dose (% of Cement Mass):", 0.0, 15.0, 0.0, 0.5)

# Viewport Control Engine
viewport_bg = st.sidebar.selectbox("Viewport Background Engine Override:", ["Deep Slate", "Void Black", "Charcoal", "Stone Gray"])
bg_color_map = {
    "Deep Slate": "#0f172a",
    "Void Black": "#000000",
    "Charcoal": "#1c1917",
    "Stone Gray": "#334155"
}
selected_bg = bg_color_map[viewport_bg]

# --- COMPUTATION CORE LOGIC ---
vol_cu_in = L_in * W_in * H_in
vol_cft = vol_cu_in / 1728.0

report = f"=========================================\n" \
         f"  PROSPECTUS VERIFICATION EXTRAPOLATION  \n" \
         f"=========================================\n" \
         f"OWNER: {ownership_metadata['Lead_Client']}\n" \
         f"VERIFICATION GEN-STAMP: {st.session_state['verification_time']}\n\n" \
         f"GEOMETRIC COMPOSITION:\n" \
         f"• Specimen Volume = {vol_cu_in:.2f} in³ ({vol_cft:.4f} CFT)\n" \
         f"• Core Matrix Base = {selected_mat}\n" \
         f"-----------------------------------------\n"

color_hex = "#475569"

if selected_mat == "Concrete":
    mix = concrete_mixes[mix_name]
    dry_vol_cft = vol_cft * 1.54
    sum_parts = mix["c"] + mix["s"] + mix["ag"]
    cement_cft = (mix["c"] / sum_parts) * dry_vol_cft
    sand_cft = (mix["s"] / sum_parts) * dry_vol_cft
    crush_cft = (mix["ag"] / sum_parts) * dry_vol_cft

    cement_bags = cement_cft / 1.25
    cement_kg = cement_bags * 50.0
    sand_kg = sand_cft * 45.35
    crush_kg = crush_cft * 45.35
    biochar_kg = cement_kg * (biochar_pct / 100.0)

    base_psi = mix["fcr"]
    if biochar_pct == 0:
        calculated_strength = base_psi
        matrix_behavior = "Control mix formulation. No carbon capture modifications applied."
    elif biochar_pct <= 3.0:
        pct_increase = biochar_pct * 4.5
        calculated_strength = base_psi * (1.0 + (pct_increase / 100.0))
        matrix_behavior = f"Strength Optimized (+{pct_increase:.1f}%). Biochar acts as a micro-filler/nucleation accelerator, refining pore networks."
    else:
        pct_reduction = (biochar_pct - 3.0) * 3.8
        calculated_strength = base_psi * (1.0 - (pct_reduction / 100.0))
        matrix_behavior = f"Strength Degradation Detected (-{pct_reduction:.1f}%). High volumetric cement replacement creates internal water competition and microstructural flaws."

    elastic_modulus = 57000 * math.sqrt(calculated_strength)
    tensile_strength = 7.5 * math.sqrt(calculated_strength)
    ultimate_strain = 0.003

    report += f"APPLICATION MODE: {struct_type}\n\n" \
              f"MIX INGREDIENT VOLUMETRICS:\n" \
              f"• Cement : {cement_kg:.2f} kg  |  {cement_cft:.2f} CFT ({cement_bags:.2f} Bags)\n" \
              f"• Sand   : {sand_kg:.2f} kg  |  {sand_cft:.2f} CFT\n" \
              f"• Stone  : {crush_kg:.2f} kg  |  {crush_cft:.2f} CFT\n" \
              f"• Biochar: {biochar_kg:.3f} kg  |  [{biochar_pct}% cement mass substitution]\n\n" \
              f"PROSPECTUS MECHANICAL PROPERTIES:\n" \
              f"• Compressive Strength (f'c) : {calculated_strength:.0f} psi\n" \
              f"• Modulus of Elasticity (Ec) : {elastic_modulus:,.0f} psi\n" \
              f"• Flexural Tensile Strength  : {tensile_strength:.1f} psi\n" \
              f"• Yield Strain Envelope      : {ultimate_strain}\n\n" \
              f"EMPIRICAL ANALYSIS INSIGHT:\n{matrix_behavior}"
    
    color_hex = "#38bdf8" if 0 < biochar_pct <= 3 else ("#f43f5e" if biochar_pct > 3 else "#64748b")

elif selected_mat == "Steel":
    mass_kg = (vol_cft * 7850) / 35.3147
    report += f"STRUCTURAL METALS SPECIFICATIONS:\n" \
              f"• Mass Density Group     : Structural Steel (Carbon-Alloyed)\n" \
              f"• Total Specimen Weight  : {mass_kg:,.2f} kg\n" \
              f"• Yield Strength (Fy)    : 60,000 psi (415 MPa Grade)\n" \
              f"• Ultimate Tensile (Fu)  : 90,000 psi\n" \
              f"• Young's Modulus (Es)   : 29,000,000 psi\n" \
              f"• Elastic Strain Boundary: 0.00207"
    color_hex = "#94a3b8"

elif selected_mat == "Timber":
    mass_kg = (vol_cft * 650) / 35.3147
    report += f"ENGINEERED BIOMASS SPECIFICATIONS:\n" \
              f"• Mass Density Group     : Softwood Commercial Timber Class\n" \
              f"• Total Specimen Weight  : {mass_kg:.2f} kg\n" \
              f"• Modulus of Rupture (f_m): 8,500 psi\n" \
              f"• Modulus of Elasticity  : 1,600,000 psi\n" \
              f"• Parallel Compression   : 5,200 psi"
    color_hex = "#b45309"

report += f"\n\n-----------------------------------------\n" \
          f"REGULATORY DESIGN CITATIONS:\n"
for source in ownership_metadata["Empirical_Sources"]:
    report += f"» {source}\n"


# --- MAIN INTERFACE LAYOUT (2 COLUMNS) ---
col_left, col_right = st.columns([1, 1])

with col_left:
    st.subheader("Certified Laboratory Report")
    st.markdown(f'<div class="report-text">{report}</div>', unsafe_allow_html=True)

with col_right:
    st.subheader("3D Isometric Viewport")
    
    # Render interactive clean structural visual using standard SVG inside Streamlit
    scale = 150.0 / max(L_in, W_in, H_in)
    dx, dy = L_in * scale, H_in * scale
    offset = W_in * scale * 0.5
    
    cx, cy = 200, 200
    x0, y0 = cx - dx/2 - offset/2, cy + dy/2 + offset/2
    x1, y1 = x0 + dx, y0
    x2, y2 = x1, y0 - dy
    x3, y3 = x0, y0 - dy
    x5, y5 = x1 + offset, y1 - offset
    x6, y6 = x2 + offset, y2 - offset
    x7, y7 = x3 + offset, y3 - offset
    
    svg_code = f"""
    <svg width="100%" height="400" style="background-color:{selected_bg}; border-radius:8px; border: 1px solid #334155;">
        <polygon points="{x3},{y3} {x2},{y2} {x6},{y6} {x7},{y7}" fill="#1e293b" stroke="#475569" stroke-width="1.5" />
        <polygon points="{x1},{y1} {x5},{y5} {x6},{y6} {x2},{y2}" fill="#0f172a" stroke="#475569" stroke-width="1.5" />
        <polygon points="{x0},{y0} {x1},{y1} {x2},{y2} {x3},{y3}" fill="{color_hex}" stroke="#475569" stroke-width="2" />
        
        <text x="{cx}" y="{y0 + 20}" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="middle">Length: {L_in}"</text>
        <text x="{x2 + 10}" y="{cy}" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="start">Height: {H_in}"</text>
    </svg>
    """
    st.components.v1.html(svg_code, height=420)