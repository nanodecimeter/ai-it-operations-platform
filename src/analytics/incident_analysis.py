import pandas as pd
from sqlalchemy import text


# 1. Load data from PostgreSQL

def load_support_tickets(engine):

    query = text("SELECT * FROM support_tickets")

    with engine.connect() as connection:
        df = pd.read_sql(query, connection)

    return df

def get_incident_frequency(df):

    incident_frequency = (
        df["incident_type"]
        .value_counts()
        .reset_index()
    )

    incident_frequency.columns = [
        "incident_type",
        "ticket_count"
    ]

    return incident_frequency


def get_resolution_time_analysis(df):

    resolution_time_analysis = (
        df.dropna(subset=["resolution_time_minutes"])
        .groupby("incident_type")["resolution_time_minutes"]
        .agg(["count", "mean", "median"])
        .reset_index()
    )

    # Rename columns
    resolution_time_analysis = resolution_time_analysis.rename(columns={
        "count": "resolved_ticket_count",
        "mean": "average_resolution_time",
        "median": "median_resolution_time"
    })

    # Calculate total time before rounding
    resolution_time_analysis["total_resolution_time"] = (
        resolution_time_analysis["resolved_ticket_count"]
        * resolution_time_analysis["average_resolution_time"]
    )

    # Round time values to 2 decimal places
    time_columns = [
        "average_resolution_time",
        "median_resolution_time",
        "total_resolution_time"
    ]

    resolution_time_analysis[time_columns] = (
        resolution_time_analysis[time_columns].round(2)
    )

    # Sort by total resolution time, highest first
    resolution_time_analysis = resolution_time_analysis.sort_values(
        by="total_resolution_time",
        ascending=False
    )

    return resolution_time_analysis


def get_reopened_analysis(df):

    """
    Analyse how frequently each incident type is reopened.
    Calculate total tickets, reopened tickets, and reopen rate.
    """

    reopened_analysis = (
        df.groupby("incident_type")
        .agg(
            total_ticket_count=("ticket_id", "count"),
            reopened_ticket_count=("reopened", "sum")
        )
        .reset_index()
    )

    # Calculate reopen percentage
    reopened_analysis["reopen_rate"] = (
        reopened_analysis["reopened_ticket_count"]
        / reopened_analysis["total_ticket_count"]
        * 100
    )

    # Round percentage to 2 decimal places
    reopened_analysis["reopen_rate"] = (
        reopened_analysis["reopen_rate"].round(2)
    )

    # Sort by reopen rate, highest first
    reopened_analysis = reopened_analysis.sort_values(
        by="reopen_rate",
        ascending=False
    )

    return reopened_analysis


