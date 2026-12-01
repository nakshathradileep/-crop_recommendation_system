
import streamlit as st
import pandas as pd
import pickle
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="AgriVision AI",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load model
@st.cache_resource
def load_model():
    with open("crop_recommendation_model.pkl", "rb") as file:
        return pickle.load(file)

model = load_model()

# Custom CSS
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #071b14;
    color: #f0f7f2;
}

[data-testid="stSidebar"] {
    background: #0d281e;
    border-right: 1px solid #244b36;
}

.hero {
    padding: 45px;
    border-radius: 24px;
    background: linear-gradient(90deg, rgba(5,25,16,.96), rgba(5,35,20,.65)),
    url("https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1600");
    background-size: cover;
    background-position: center;
    border: 1px solid #315b40;
    margin-bottom: 28px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
}

.hero p {
    color: #d0e7d5;
    font-size: 16px;
}

.metric-card {
    background: #102d20;
    border: 1px solid #28523a;
    padding: 22px;
    border-radius: 18px;
    min-height: 120px;
}

.metric-label {
    color: #a8c9b1;
    font-size: 13px;
}

.metric-value {
    color: #8de0a3;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.section-title {
    color: #a5e6b3;
    font-size: 23px;
    font-weight: 700;
    margin-top: 25px;
}

div.stButton > button {
    background: linear-gradient(90deg, #16834b, #31b76b);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 25px;
    font-weight: 700;
    width: 100%;
}

div.stButton > button:hover {
    background: #39cc79;
    color: white;
}

.result-card {
    background: linear-gradient(135deg, #123d27, #195b37);
    border: 1px solid #4a9b62;
    padding: 30px;
    border-radius: 20px;
    text-align: center;
}

.result-card h2 {
    color: #9bf0ad;
    font-size: 34px;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("# 🌱 AgriVision AI")
st.sidebar.caption("INTELLIGENT AGRICULTURE PLATFORM")
st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    ["Dashboard", "Crop Recommendation", "Analytics", "About"]
)

st.sidebar.divider()
st.sidebar.caption("Powered by Machine Learning")

# Dashboard
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Grow Smarter with AI.</h1>
        <p>Intelligent crop recommendations powered by machine learning.</p>
        <p>Make informed agricultural decisions using soil and climate data.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Your Smart Agriculture Dashboard")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">AI TECHNOLOGY</div>
            <div class="metric-value">Random Forest</div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">INPUT PARAMETERS</div>
            <div class="metric-value">07</div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="metric-card">
            <div class="metric-label">PREDICTION TYPE</div>
            <div class="metric-value">Crop Selection</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-title">Technology for Better Farming</div>',
                unsafe_allow_html=True)

    st.image(
        "https://images.unsplash.com/photo-1500382017468-9049fed747ef?w=1400",
        use_container_width=True
    )

    st.write(
        "AgriVision AI analyzes soil nutrients and environmental "
        "conditions to recommend a crop using a trained machine learning model."
    )

# Crop Recommendation
elif page == "Crop Recommendation":

    st.title("🌿 AI Crop Recommendation")
    st.write("Enter your soil and environmental information.")

    with st.form("crop_form"):

        st.subheader("Soil Nutrients")

        col1, col2, col3 = st.columns(3)

        with col1:
            N = st.number_input("Nitrogen (N)", min_value=0.0, value=50.0)

        with col2:
            P = st.number_input("Phosphorus (P)", min_value=0.0, value=50.0)

        with col3:
            K = st.number_input("Potassium (K)", min_value=0.0, value=50.0)

        st.subheader("Environmental Conditions")

        col4, col5 = st.columns(2)

        with col4:
            temperature = st.number_input("Temperature (°C)", value=25.0)
            humidity = st.number_input(
                "Humidity (%)", min_value=0.0, max_value=100.0, value=70.0
            )

        with col5:
            ph = st.number_input(
                "Soil pH", min_value=0.0, max_value=14.0, value=6.5
            )
            rainfall = st.number_input(
                "Rainfall (mm)", min_value=0.0, value=100.0
            )

        submitted = st.form_submit_button("✨ Analyze & Recommend Crop")

    if submitted:

        input_data = pd.DataFrame([{
            "N": N,
            "P": P,
            "K": K,
            "temperature": temperature,
            "humidity": humidity,
            "ph": ph,
            "rainfall": rainfall
        }])

        prediction = model.predict(input_data)[0]

        st.session_state["prediction"] = prediction
        st.session_state["input_data"] = input_data

    if "prediction" in st.session_state:

        prediction = st.session_state["prediction"]

        st.markdown("---")
        st.markdown("### Your AI Recommendation")

        st.markdown(f"""
        <div class="result-card">
            <p>RECOMMENDED CROP</p>
            <h2>{prediction.capitalize()}</h2>
            <p>Predicted by your trained Random Forest model</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("### Input Summary")
        st.dataframe(
            st.session_state["input_data"],
            use_container_width=True
        )

        if st.button("Clear Recommendation"):
            del st.session_state["prediction"]
            del st.session_state["input_data"]
            st.rerun()

# Analytics
elif page == "Analytics":

    st.title("📊 Analytics Dashboard")
    st.write("Explore the agricultural dataset and model insights.")

    try:
        df = pd.read_csv("Crop_recommendation.csv")

        crop_counts = df["label"].value_counts().reset_index()
        crop_counts.columns = ["Crop", "Count"]

        fig = px.bar(
            crop_counts,
            x="Crop",
            y="Count",
            title="Crop Distribution",
            color="Count",
            template="plotly_dark"
        )

        st.plotly_chart(fig, use_container_width=True)

        corr = df.drop(columns=["label"]).corr()

        fig2 = px.imshow(
            corr,
            text_auto=True,
            color_continuous_scale="Greens",
            title="Feature Correlation"
        )

        st.plotly_chart(fig2, use_container_width=True)

    except FileNotFoundError:
        st.warning(
            "Dataset file Crop_recommendation.csv is not available. "
            "Place it in the project folder to enable analytics."
        )

# About
elif page == "About":

    st.title("About AgriVision AI")

    st.image(
        "https://images.unsplash.com/photo-1499529112087-3cb3b73cec95?w=1400",
        use_container_width=True
    )

    st.markdown("""
    ### Project Overview

    AgriVision AI is a machine learning-based crop recommendation system.

    **Problem:** Choosing suitable crops based on soil and environmental
    conditions can be challenging.

    **Proposed Solution:** Use a trained Random Forest Classifier to
    recommend crops based on seven agricultural parameters.

    ### Technologies

    - Python
    - Streamlit
    - Pandas
    - Scikit-learn
    - Plotly
    - Random Forest Classifier

    ### Project Objective

    Demonstrate how machine learning can support agricultural
    decision-making through data-driven crop recommendations.
    """)

st.markdown("---")
st.markdown(
    "<center>AgriVision AI | Smart Agriculture Through Machine Learning</center>",
    unsafe_allow_html=True
)
