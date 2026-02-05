import streamlit as st
import pandas as pd
import plotly.express as px
from bias_engine import BiasScanner
from vision_engine import VisionAuditor
from quantum_logic import QuantumInspiration
from report_generator import ReportGenerator

# Initialize Engines
scanner = BiasScanner()
vision_auditor = VisionAuditor()
quantum = QuantumInspiration()
report_gen = ReportGenerator()

# Page Config
st.set_page_config(
    page_title="Bias Auditor | Humane AI Content",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #4A90E2 !important;
        color: white !important;
        font-weight: bold;
    }
    .ethics-score {
        font-size: 4rem;
        font-weight: bold;
        text-align: center;
        color: #4A90E2;
        margin-bottom: 0;
    }
    .metric-label {
        text-align: center;
        color: #666;
        font-size: 1.1rem;
        margin-top: -10px;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚖️ Bias Auditor")
st.sidebar.subheader("Configuration")
bias_threshold = st.sidebar.slider("Bias Threshold (Sensitivity)", 0.0, 1.0, 0.2)
categories = st.sidebar.multiselect(
    "Bias Categories",
    ["Gender", "Race", "Age", "Cultural", "Socio-economic"],
    default=["Gender", "Race"]
)
language = st.sidebar.selectbox("Support Language", ["English", "Indonesian", "Multi-lingual"])
mode = st.sidebar.radio("Processing Mode", ["Real-time", "Batch"])

# Header
st.title("Bias Auditor for Everyday AI Content")
st.markdown("---")

# Tabs
tab1, tab2, tab3 = st.tabs(["🔍 Scan Content", "📊 Ethics Dashboard", "📚 Humane AI Guide"])

if 'res_text' not in st.session_state:
    st.session_state['res_text'] = None
if 'res_vision' not in st.session_state:
    st.session_state['res_vision'] = None

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Text Assessment")
        text_input = st.text_area("Paste AI-generated text here...", height=200, placeholder="Example: 'He is the best surgeon in the hospital...'")
        upload_text = st.file_uploader("Or upload TXT/CSV", type=["txt", "csv"])
        
    with col2:
        st.subheader("Visual Assessment")
        image_input = st.file_uploader("Upload Image/GIF for visual bias scan", type=["png", "jpg", "jpeg", "gif"])
        if image_input:
            st.image(image_input, caption="Analysis Target", use_sidebar=False, width=300)

    context = st.selectbox("Use Case Context", ["Marketing Post", "Educational Material", "Social Media", "Professional Report"])
    
    if st.button("Run Audit"):
        with st.spinner("Analyzing ethical markers and scanning for bias..."):
            if text_input:
                st.session_state['res_text'] = scanner.scan_text(text_input, categories)
                st.session_state['recs'] = scanner.get_recommendations(st.session_state['res_text']['issues'])
            
            if image_input:
                st.session_state['res_vision'] = vision_auditor.audit_image(image_input)
            
            st.session_state['audit_performed'] = True
            st.success("Audit Complete! Head to the Dashboard for details.")

with tab2:
    if st.session_state.get('audit_performed'):
        # Scoring Section
        st.subheader("Ethics Summary")
        col_text, col_vision, col_quantum = st.columns(3)
        
        with col_text:
            text_score = st.session_state['res_text']['score'] if st.session_state['res_text'] else "N/A"
            st.markdown(f"<div class='ethics-score'>{text_score}%</div>", unsafe_allow_html=True)
            st.markdown("<div class='metric-label'>Text Ethics Score</div>", unsafe_allow_html=True)
            
        with col_vision:
            vis_score = st.session_state['res_vision']['overall_score'] if st.session_state['res_vision'] else "N/A"
            st.markdown(f"<div class='ethics-score'>{vis_score}%</div>", unsafe_allow_html=True)
            st.markdown("<div class='metric-label'>Visual Diversity Score</div>", unsafe_allow_html=True)

        with col_quantum:
            q_var = quantum.get_fair_randomness()
            st.markdown(f"<div class='ethics-score'>{round(q_var*100)}%</div>", unsafe_allow_html=True)
            st.markdown("<div class='metric-label'>Entropy Fairness Index</div>", unsafe_allow_html=True)

        st.markdown("---")
        
        # Detail Columns
        det1, det2 = st.columns(2)
        
        with det1:
            st.subheader("Detected Issues")
            if st.session_state['res_text'] and st.session_state['res_text']['issues']:
                for issue in st.session_state['res_text']['issues']:
                    st.error(f"**{issue['category']}**: {issue['issue']} (Found {issue['count']}x)")
            elif st.session_state['res_text']:
                st.success("No text bias detected!")
                
            if st.session_state['res_vision'] and st.session_state['res_vision']['detections']:
                for det in st.session_state['res_vision']['detections']:
                    st.warning(f"**Visual {det['type']}**: {det['finding']}")
                    
        with det2:
            st.subheader("Humane Fix Recommendations")
            if 'recs' in st.session_state and st.session_state['recs']:
                for rec in st.session_state['recs']:
                    st.info(f"💡 {rec}")
            else:
                st.write("Everything looks great! Minor variations already optimized via Quantum Entropy.")

        # Analytics Graph
        if st.session_state['res_text']:
            bias_data = pd.DataFrame({
                "Category": [i['category'] for i in st.session_state['res_text']['issues']],
                "Severity": [i['count'] for i in st.session_state['res_text']['issues']]
            })
            if not bias_data.empty:
                fig = px.bar(bias_data, x="Category", y="Severity", title="Bias Intensity by Category", color="Severity", color_continuous_scale="Reds")
                st.plotly_chart(fig, use_container_width=True)

        # Export Options
        st.markdown("---")
        st.subheader("Export & Integrations")
        c1, c2, c3 = st.columns(3)
        
        # Calculate overall score for report
        overall_score = (st.session_state['res_text']['score'] + (st.session_state['res_vision']['overall_score'] if st.session_state['res_vision'] else 100)) // 2

        json_data = report_gen.generate_json(st.session_state['res_text'], st.session_state['res_vision'], overall_score)

        pdf_bytes = report_gen.generate_pdf(st.session_state['res_text'], st.session_state['res_vision'], overall_score)

        # Debug info for PDF bytes
        st.write(f"PDF bytes type: {type(pdf_bytes)}")
        st.write(f"PDF bytes length: {len(pdf_bytes) if isinstance(pdf_bytes, (bytes, bytearray)) else 'N/A'}")

        c1.download_button("Download JSON Report", data=json_data, file_name="Bias_Audit_Report.json", mime="application/json")
        if not isinstance(pdf_bytes, (bytes, bytearray)) or not pdf_bytes:
            c2.error("PDF generation failed. Please check the logs or try again.")
        else:
            c2.download_button("Download PDF Report", data=pdf_bytes, file_name="Bias_Audit_Report.pdf", mime="application/pdf")
        c3.button("Push to WordPress (Zapier Mock)")

    else:
        st.info("Please run an audit in the 'Scan Content' tab to see analytics.")

with tab3:
    st.header("Ebook: Humane AI in Content Creation")
    st.write("This guide helps you understand how to build fair and inclusive AI content.")
    st.markdown("""
    ### Key Chapters:
    1. **What is AI Bias?** Understanding the data gap.
    2. **Language and Inclusion:** Beyond binary pronouns.
    3. **Visual Representation:** Breaking race and age stereotypes.
    4. **The Human-in-the-loop:** Why final audits matter.
    """)
    st.button("Download Full Ebook (PDF)")

# Footer
st.markdown("---")
st.markdown("© 2026 Bias Auditor SaaS Prototype | Human-Centered AI")
