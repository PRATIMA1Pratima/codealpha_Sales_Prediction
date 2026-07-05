import streamlit as st
import pandas as pd
import pickle
import matplotlib.pyplot as plt

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="Sales Prediction Dashboard",
    page_icon="📈",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.main{
background-color:#F8FAFC;
}

h1{
color:#0F172A;
text-align:center;
}

.stButton>button{
width:100%;
background-color:#2563EB;
color:white;
font-size:18px;
border-radius:10px;
height:3.2em;
}

.stButton>button:hover{
background-color:#1D4ED8;
color:white;
}

.metric-card{
padding:20px;
border-radius:15px;
background:#EFF6FF;
}

</style>
""",unsafe_allow_html=True)

# ---------------- LOAD MODEL ---------------- #

model=pickle.load(open("models/sales_models.pkl","rb"))

feature_importance=pd.read_csv("models/feature_importance.csv")

# ---------------- TITLE ---------------- #

st.title("📈 Sales Prediction using Machine Learning")

st.write(
"""
Predict future sales based on advertising expenditure using a trained
Random Forest Machine Learning model.
"""
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("Project Information")

st.sidebar.success("Model : Random Forest Regressor")

st.sidebar.write("### Performance")

st.sidebar.write("✅ R² Score : 0.92")

st.sidebar.write("Cross Validation : 5 Fold")

st.sidebar.write("Hyperparameter Tuning : RandomizedSearchCV")

st.sidebar.write("---")

st.sidebar.info(
"""
Developed as an Industry Level Machine Learning Internship Project.
"""
)

# ---------------- INPUTS ---------------- #

st.header("Enter Advertisement Budget")

c1,c2,c3=st.columns(3)

with c1:

    tv=st.number_input(
        "TV Budget",
        min_value=0.0,
        value=150.0
    )

with c2:

    radio=st.number_input(
        "Radio Budget",
        min_value=0.0,
        value=25.0
    )

with c3:

    newspaper=st.number_input(
        "Newspaper Budget",
        min_value=0.0,
        value=20.0
    )

# ---------------- PREDICTION ---------------- #

if st.button("Predict Sales"):

    input_data=pd.DataFrame({

        "TV":[tv],
        "Radio":[radio],
        "Newspaper":[newspaper]

    })

    prediction=model.predict(input_data)

    st.success(f"Predicted Sales : {prediction[0]:.2f} Units")

    st.metric(
        label="Estimated Sales",
        value=f"{prediction[0]:.2f}"
    )

# ---------------- FEATURE IMPORTANCE ---------------- #

st.write("---")

st.subheader("Feature Importance")

fig,ax=plt.subplots(figsize=(7,4))

ax.barh(
    feature_importance["Feature"],
    feature_importance["Importance"]
)

ax.set_xlabel("Importance")

st.pyplot(fig)

# ---------------- PROJECT METRICS ---------------- #

st.write("---")

st.subheader("Model Performance")

m1,m2,m3=st.columns(3)

m1.metric("R² Score","0.92")

m2.metric("Algorithm","Random Forest")

m3.metric("Validation","5 Fold CV")

# ---------------- DOWNLOAD SAMPLE ---------------- #

st.write("---")

sample=pd.DataFrame({
    "TV":[tv],
    "Radio":[radio],
    "Newspaper":[newspaper],
    "Predicted Sales":[prediction[0] if 'prediction' in locals() else None]
})

csv=sample.to_csv(index=False)

st.download_button(
    "📥 Download Prediction",
    csv,
    file_name="sales_prediction.csv",
    mime="text/csv"
)

# ---------------- FOOTER ---------------- #

st.write("---")

st.caption(
"Developed by Pratima | Machine Learning Internship Project | Streamlit Dashboard"
)