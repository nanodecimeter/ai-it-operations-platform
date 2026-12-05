import pandas as pd

def standardise_columns(df):

    df = df.copy()

    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(r"\s+", "_", regex=True)
    )
    return df

def remove_duplicates(df):
    """
    Remove records with duplicate ticket IDs.
    """

    df = df.copy()

    duplicate_count = df["ticket_id"].duplicated().sum()
    print(f"Duplicate ticket IDs found: {duplicate_count}")

    # Remove duplicate ticket IDs
    df = df.drop_duplicates(
        subset=["ticket_id"],
        keep="first"
    )

    return df

def convert_data_types(df):
    """Convert columns into their appropriate data types."""

    df = df.copy()

    # Convert dates
    date_columns = ["created_at", "resolved_at"]

    for column in date_columns:
        df[column] = pd.to_datetime(
            df[column],
            errors="coerce"
        )

    # Convert numeric columns
    df["resolution_time_minutes"] = pd.to_numeric(
        df["resolution_time_minutes"],
        errors="coerce"
    )

    # Convert Boolean column
    df["reopened"] = df["reopened"].astype("boolean")

    # Convert ticket ID to string
    df["ticket_id"] = df["ticket_id"].astype("string")

    return df

def handle_missing_values(df):

    df = df.copy()

    # Columns that must not contain missing values
    required_columns = [
        "ticket_id",
        "created_at",
        "incident_type",
        "description",
        "category",
        "priority",
        "status"
    ]

    # Check required columns
    missing_required = df[required_columns].isnull().sum()

    if missing_required.any():
        print("Missing values in required columns:")
        print(missing_required[missing_required > 0])

    # Preserve missing resolution dates and times
    # for unresolved tickets

    return df

def clean_tickets(df):

    df = standardise_columns(df)

    df = convert_data_types(df)

    df = handle_missing_values(df)

    df = remove_duplicates(df)

    return df