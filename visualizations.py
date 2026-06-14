"""
visualizations.py

Functions for:
1. Grade Distribution
2. Pass/Fail Analysis
3. Gender Performance
4. Study Time Analysis
5. Absences Analysis
6. Correlation Heatmap
7. Feature Correlation with Final Grade
"""

import matplotlib.pyplot as plt
import seaborn as sns

# Better graph styling
sns.set_style("whitegrid")

# GRADE DISTRIBUTION
def plot_grade_distribution(df):

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.histplot(
        df["G3"],
        bins=10,
        kde=True,
        ax=ax
    )
    ax.set_title("Distribution of Final Grades (G3)")
    ax.set_xlabel("Final Grade")
    ax.set_ylabel("Number of Students")

    return fig

# PASS / FAIL ANALYSIS
def plot_pass_fail(df):

    pass_fail_counts = (
        df["Pass_Status"]
        .value_counts()
    )

    fig, ax = plt.subplots(figsize=(6, 6))

    ax.pie(
        pass_fail_counts,
        labels=pass_fail_counts.index,
        autopct="%1.1f%%"
    )

    ax.set_title("Pass vs Fail Distribution")

    return fig

# Gender Performance
def plot_gender_performance(df):

    fig, ax = plt.subplots(figsize=(6, 5))

    sns.barplot(
        data=df,
        x="sex",
        y="G3",
        estimator="mean",
        ax=ax
    )

    ax.set_title("Average Grade by Gender")
    ax.set_xlabel("Gender")
    ax.set_ylabel("Average Grade")

    return fig

# Study Time vs Grade
def plot_studytime_performance(df):

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.boxplot(
        data=df,
        x="studytime",
        y="G3",
        ax=ax
    )

    ax.set_title("Study Time vs Final Grade")
    ax.set_xlabel("Study Time")
    ax.set_ylabel("Final Grade")

    return fig

# Absences vs Grade
def plot_absences_vs_grade(df):

    fig, ax = plt.subplots(figsize=(8, 5))

    sns.scatterplot(
        data=df,
        x="absences",
        y="G3",
        ax=ax
    )

    ax.set_title("Absences vs Final Grade")
    ax.set_xlabel("Absences")
    ax.set_ylabel("Final Grade")

    return fig

# Correlation Heatmap
def plot_correlation_heatmap(df):

    numeric_df = df.select_dtypes(
        include=["int64", "float64"]
    )

    fig, ax = plt.subplots(
        figsize=(12, 8)
    )

    sns.heatmap(
        numeric_df.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        ax=ax
    )

    ax.set_title(
        "Correlation Heatmap"
    )

    return fig

# Feature Correlation with Final Grade
def plot_grade_correlations(df):

    correlations = (
        df.select_dtypes(
            include=["int64", "float64"]
        )
        .corr()["G3"]
        .sort_values(
            ascending=False
        )
    )

    fig, ax = plt.subplots(
        figsize=(8, 6)
    )

    correlations.plot(
        kind="bar",
        ax=ax
    )

    ax.set_title(
        "Features Correlated with Final Grade"
    )

    ax.set_ylabel(
        "Correlation Value"
    )

    return fig