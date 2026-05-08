import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from src.models.pricing_engine import PricingEngine
from src.models.benchmarker import Benchmarker
from src.models.roi_predictor import ROIPredictor

# Page Config
st.set_page_config(page_title="Influencer Pricing Engine", layout="wide")

# Custom CSS for Premium Agency Look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stMetric {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    h1, h2, h3 {
        color: #1c1c1e;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize Models
def load_models():
    engine = PricingEngine()
    benchmarker = Benchmarker()
    predictor = ROIPredictor()
    return engine, benchmarker, predictor

engine, bm, predictor = load_models()

# Sidebar Navigation
st.sidebar.title("Influencer Pricing Engine")
page = st.sidebar.radio("Go to", ["Pricing Tool", "Market Benchmarking", "ROI Forecast & Scenarios"])

# --- Pricing Tool Page ---
if page == "Pricing Tool":
    st.title("💰 Standardized Pricing Framework")
    st.markdown("Generate data-driven, defensible influencer rates based on 2024/2025 industry benchmarks.")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Influencer Parameters")
        platform = st.selectbox("Platform", ["Instagram", "TikTok", "YouTube"])
        category = st.selectbox("Category Niche", list(engine.CATEGORY_MULTIPLIERS.keys()))
        followers = st.number_input("Follower Count", min_value=1000, value=100000, step=1000)
        er = st.slider("Engagement Rate (%)", 0.1, 20.0, 3.0) / 100.0
        objective = st.selectbox("Campaign Objective", ["Awareness", "Engagement", "Conversion"])
        
    with col2:
        st.subheader("Pricing Output")
        rate = engine.calculate_rate(followers, platform, category, objective, er)
        
        st.metric(label="Defensible Rate (USD)", value=f"${rate:,.2f}")
        
        st.info("**Defensible Logic Summary**")
        logic_text = engine.generate_defensible_logic(followers, platform, category, objective, rate, er)
        st.write(logic_text)
        
        # --- Export Options ---
        from fpdf import FPDF
        
        def create_pdf(p, c, f, e, o, r, l):
            pdf = FPDF()
            pdf.add_page()
            # Header
            pdf.set_font("Helvetica", "B", 20)
            pdf.set_text_color(28, 28, 30)
            pdf.cell(0, 15, "Influencer Pricing Engine", ln=True, align="C")
            pdf.ln(10)
            
            # Metrics
            pdf.set_font("Helvetica", "B", 12)
            pdf.cell(0, 10, f"Campaign Overview: {p} - {c}", ln=True)
            pdf.set_font("Helvetica", "", 10)
            pdf.cell(0, 8, f"Follower Count: {f:,}", ln=True)
            pdf.cell(0, 8, f"Engagement Rate: {e*100:.1f}%", ln=True)
            pdf.cell(0, 8, f"Campaign Objective: {o}", ln=True)
            pdf.ln(5)
            
            # Price
            pdf.set_font("Helvetica", "B", 14)
            pdf.set_text_color(0, 123, 255)
            pdf.cell(0, 12, f"Proposed Investment: ${r:,.2f}", ln=True)
            pdf.ln(10)
            
            # Logic
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Helvetica", "B", 12)
            pdf.cell(0, 10, "Defensible Logic:", ln=True)
            pdf.set_font("Helvetica", "", 10)
            pdf.multi_cell(0, 8, l)
            
            return pdf.output()

        col_ex1, col_ex2 = st.columns(2)
        
        with col_ex1:
            proposal_text = f"INFLUENCER PRICING PROPOSAL\n{platform} - {category}\nRate: ${rate}\n\n{logic_text}"
            st.download_button(
                label="Export TXT",
                data=proposal_text,
                file_name=f"proposal_{platform}.txt",
                mime="text/plain",
                use_container_width=True
            )
            
        with col_ex2:
            pdf_bytes = create_pdf(platform, category, followers, er, objective, rate, logic_text)
            st.download_button(
                label="Export PDF",
                data=bytes(pdf_bytes),
                file_name=f"proposal_{platform}.pdf",
                mime="application/pdf",
                use_container_width=True
            )

# --- Market Benchmarking Page ---
elif page == "Market Benchmarking":
    st.title("📊 Market Benchmarking")
    st.markdown("Compare proposed rates against the distribution of 2,000+ influencers in our proprietary roster.")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("Benchmark Proposal")
        b_platform = st.selectbox("Platform", ["Instagram", "TikTok", "YouTube"])
        b_followers = st.number_input("Follower Count", min_value=1000, value=50000, step=1000)
        b_price = st.number_input("Proposed Price (USD)", value=1000)
        
        analysis = bm.benchmark_price(b_price, b_followers, b_platform)
        
        st.metric(label="Market Variance", value=f"{analysis['variance_pct']}%")
        
        # Red/Amber/Green Logic
        if analysis['status'] == "Overpriced":
            st.error(f"🚩 **{analysis['status']}**: This rate is significantly above market norms.")
        elif analysis['status'] == "Great Value":
            st.success(f"✅ **{analysis['status']}**: This is a highly efficient rate for this creator.")
        else:
            st.warning(f"⚖️ **Fair Market Value**: This rate aligns with current market standards.")
        
    with col2:
        st.subheader("Market Distribution")
        # Filter roster for distribution plot
        dist_df = bm.df[bm.df['platform'] == b_platform]
        
        fig = px.histogram(
            dist_df, 
            x='fmv', 
            nbins=50, 
            title=f"Market Rate Distribution for {b_platform}",
            labels={'fmv': 'Fair Market Value (USD)'}
        )
        fig.update_layout(yaxis_title="Number of Influencers")
        fig.add_vline(x=b_price, line_dash="dash", line_color="red", annotation_text="Proposed Price")
        st.plotly_chart(fig, use_container_width=True)

# --- ROI Forecast Page ---
elif page == "ROI Forecast & Scenarios":
    st.title("📈 ROI Forecast & Scenarios")
    st.markdown("Predict campaign outcomes and simulate budget allocation across platforms.")
    
    total_budget = st.slider("Total Campaign Budget (USD)", 5000, 500000, 50000, step=5000)
    
    st.subheader("Platform Allocation Mix")
    col1, col2, col3 = st.columns(3)
    with col1: ig_weight = st.slider("Instagram %", 0, 100, 50)
    with col2: tt_weight = st.slider("TikTok %", 0, 100, 30)
    with col3: yt_weight = st.slider("YouTube %", 0, 100, 20)
    
    # Normalize weights
    total_weight = ig_weight + tt_weight + yt_weight
    mix = {
        'Instagram': ig_weight / total_weight,
        'TikTok': tt_weight / total_weight,
        'YouTube': yt_weight / total_weight
    }
    
    results = predictor.run_scenario(total_budget, mix)
    results_df = pd.DataFrame(results)
    
    st.subheader("Predicted Outcomes")
    m1, m2, m3 = st.columns(3)
    m1.metric("Total Conversions", f"{results_df['predicted_conversions'].sum():,.0f}")
    m2.metric("Avg. ROAS", f"{results_df['predicted_roas'].mean():,.2f}x")
    m3.metric("Efficiency Score", "High")
    
    fig = px.bar(
        results_df, 
        x='platform', 
        y='predicted_conversions', 
        color='platform', 
        title="Forecasted Conversions by Platform Allocation",
        labels={
            'platform': 'Social Platform',
            'predicted_conversions': 'Forecasted Conversions',
            'platform': 'Channel'
        }
    )
    fig.update_layout(xaxis_title="Social Media Platform", yaxis_title="Forecasted Conversion Volume")
    st.plotly_chart(fig, use_container_width=True)

st.sidebar.markdown("---")
st.sidebar.caption("v1.0 | Data-Driven Influencer Strategy Portfolio")
