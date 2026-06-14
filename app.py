import streamlit as st

from data_preprocessing import preprocess_data
from analysis import get_basic_stats, generate_insights

from visualizations import (
    plot_grade_distribution,
    plot_pass_fail,
    plot_gender_performance,
    plot_studytime_performance,
    plot_absences_vs_grade,
    plot_correlation_heatmap,
    plot_grade_correlations
)


# PAGE CONFIG
st.set_page_config(
    page_title="Student Performance Dashboard",
    layout="wide"
)


# PREMIUM UI (CSS)
st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(135deg, #eef2ff, #f5f3ff);
    font-family: 'Segoe UI';
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #4f46e5, #7c3aed);
    color: white;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: white;
}

/* Main title */
.title {
    font-size: 42px;
    font-weight: 700;
    background: linear-gradient(90deg, #4f46e5, #7c3aed);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 10px;
}

/* Subtitle */
.subtitle {
    font-size: 16px;
    color: #4b5563;
    margin-bottom: 25px;
}

/* Cards */
.card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 6px 18px rgba(0,0,0,0.08);
    text-align: center;
}

/* Section title */
.section {
    font-size: 22px;
    font-weight: 600;
    color: #4338ca;
    margin-top: 25px;
    margin-bottom: 10px;
}

</style>
""", unsafe_allow_html=True)

# LOAD DATA
df = preprocess_data()

# SIDEBAR FILTERS
st.sidebar.title("Filters")

gender_filter = st.sidebar.multiselect(
    "Gender",
    df["sex"].unique(),
    default=df["sex"].unique()
)

study_filter = st.sidebar.multiselect(
    "Study Time",
    sorted(df["studytime"].unique()),
    default=sorted(df["studytime"].unique())
)

filtered_df = df[
    (df["sex"].isin(gender_filter)) &
    (df["studytime"].isin(study_filter))
]

# HEADER
st.markdown('<div class="title">Student Performance Dashboard</div>', unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Advanced analytics of student academic performance using Python, Pandas, NumPy and Visualization libraries</div>',
    unsafe_allow_html=True
)

# KPI METRICS (PREMIUM CARDS)
stats = get_basic_stats(filtered_df)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class="card">
        <h3>{stats['total_students']}</h3>
        <p>Total Students</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <h3>{stats['average_grade']}</h3>
        <p>Average Grade</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card">
        <h3>{stats['highest_grade']}</h3>
        <p>Highest Score</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="card">
        <h3>{stats['lowest_grade']}</h3>
        <p>Lowest Score</p>
    </div>
    """, unsafe_allow_html=True)

# DATA PREVIEW
st.markdown('<div class="section">Dataset Overview</div>', unsafe_allow_html=True)
st.dataframe(filtered_df, use_container_width=True)

# VISUALS GRID
st.markdown('<div class="section">Performance Insights</div>', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.pyplot(plot_grade_distribution(filtered_df))

with col2:
    st.pyplot(plot_pass_fail(filtered_df))

col3, col4 = st.columns(2)

with col3:
    st.pyplot(plot_gender_performance(filtered_df))

with col4:
    st.pyplot(plot_studytime_performance(filtered_df))

col5, col6 = st.columns(2)

with col5:
    st.pyplot(plot_absences_vs_grade(filtered_df))

with col6:
    st.pyplot(plot_grade_correlations(filtered_df))

# HEATMAP FULL WIDTH
st.markdown('<div class="section">Correlation Analysis</div>', unsafe_allow_html=True)
st.pyplot(plot_correlation_heatmap(filtered_df))

# INSIGHTS BOX
st.markdown('<div class="section">Key Insights</div>', unsafe_allow_html=True)

insights = generate_insights(filtered_df)

st.success(f"""
Average Grade: {insights['average_grade']}
Highest Grade: {insights['highest_grade']}
Lowest Grade: {insights['lowest_grade']}
Pass Rate: {insights['pass_rate']}%
""")

# DOWNLOAD BUTTON
csv = filtered_df.to_csv(index=False)

st.download_button(
    "Download Dataset",
    csv,
    "student_data.csv",
    "text/csv"
)