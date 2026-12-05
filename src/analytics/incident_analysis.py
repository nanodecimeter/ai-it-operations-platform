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