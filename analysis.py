"""
analysis.py

Functions for:
1. Basic statistics
2. Performance analysis
3. Group analysis
4. Insights generation
"""

import numpy as np
import pandas as pd

# BASIC STATISTICS
def get_basic_stats(df):

    stats = {
        "total_students": len(df),

        "average_grade": round(
            np.mean(df["G3"]), 2
        ),

        "median_grade": round(
            np.median(df["G3"]), 2
        ),

        "highest_grade": np.max(df["G3"]),

        "lowest_grade": np.min(df["G3"]),

        "std_grade": round(
            np.std(df["G3"]), 2
        )
    }

    return stats


# PASS / FAIL ANALYSIS
def pass_fail_analysis(df):
    return df["Pass_Status"].value_counts()


# GENDER PERFORMANCE
def gender_performance(df):
    return (df.groupby("sex")["G3"].mean().sort_values(ascending=False))

# STUDY TIME PERFORMANCE
def studytime_performance(df):
    return (df.groupby("studytime")["G3"].mean().sort_values(ascending=False))

# FAILURES PERFORMANCE
def failures_performance(df):
    return (df.groupby("failures")["G3"].mean().sort_values(ascending=False))


# ABSENCES PERFORMANCE
def absences_performance(df):
    return (df.groupby("absences")["G3"].mean().sort_index())

# PARENT EDUCATION IMPACT
def parent_education_performance(df):
    df["Parent_Education"] = (df["Medu"] + df["Fedu"]) / 2
    return (df.groupby("Parent_Education")["G3"].mean().sort_index())

# TOP STUDENTS
def top_students(df, n=10):
    return (df.sort_values(by="G3",ascending=False).head(n))


# BOTTOM STUDENTS
def bottom_students(df, n=10):
    return (df.sort_values(by="G3",ascending=True).head(n))

# CORRELATION
def correlation_matrix(df):
    numeric_df = df.select_dtypes(include=["int64", "float64"])
    return numeric_df.corr()

# STRONGEST FACTORS

def strongest_factors(df):
    corr = (df.select_dtypes(include=["int64", "float64"]).corr()["G3"].sort_values(ascending=False))
    return corr

# INSIGHTS
def generate_insights(df):
    avg_grade = round(np.mean(df["G3"]), 2)
    highest_grade = np.max(df["G3"])
    lowest_grade = np.min(df["G3"])
    pass_rate = round((len(df[df["G3"] >= 10])/ len(df)) * 100,2)
    insights = {
        "average_grade":
            avg_grade,

        "highest_grade":
            highest_grade,

        "lowest_grade":
            lowest_grade,

        "pass_rate":
            pass_rate
    }

    return insights