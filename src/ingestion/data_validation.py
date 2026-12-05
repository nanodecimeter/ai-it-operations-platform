
REQUIRED_COLUMNS = [
    "ticket_id",
    "created_at",
    "resolved_at",
    "incident_type",
    "description",
    "category",
    "priority",
    "status",
    "resolution_time_minutes",
    "resolution",
    "assigned_team",
    "reopened",
    "automation_suitability",
    "suggested_safe_action",
    "source",
    "environment"
]

RESOLVED_STATUSES = {
    "Closed",
    "Resolved",
    "Resolved - Reopened"
}

UNRESOLVED_STATUSES = {
    "Escalated",
    "In Progress"
}


def validate_columns(df):
    # Check required columns exist
    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    return True

def validate_missing_values(df):

    required_fields = [
        "ticket_id",
        "created_at",
        "incident_type",
        "description",
        "category",
        "priority",
        "status",
        "reopened",
        "assigned_team",
        "automation_suitability",
        "suggested_safe_action",
        "source",
        "environment"
    ]

    missing_values = df[required_fields].isnull().sum()

    if missing_values.any():
        raise ValueError(
            f"Missing values in required fields:\n"
            f"{missing_values[missing_values > 0]}"
        )

    return True

def validate_ticket_ids(df):

    # Check for missing ticket IDs
    if df["ticket_id"].isnull().any():
        raise ValueError("Ticket IDs cannot be missing")

    # Check for duplicate ticket IDs
    duplicates = df["ticket_id"].duplicated()

    if duplicates.any():
        duplicate_ids = df.loc[duplicates, "ticket_id"].tolist()

        raise ValueError(
            f"Duplicate ticket IDs found: {duplicate_ids}"
        )

    return True

def validate_priorities(df):

    valid_priorities = {
        "P1 - Critical",
        "P2 - High",
        "P3 - Medium",
        "P4 - Low"
    }

    invalid_priorities = set(df["priority"].unique()) - valid_priorities

    if invalid_priorities:
        raise ValueError(
            f"Invalid priorities found: {invalid_priorities}"
        )

    return True

def validate_status(df):

    valid_statuses = {
        "Closed",
        "Escalated",
        "In Progress",
        "Resolved",
        "Resolved - Reopened"
    }

    invalid_statuses = set(df["status"].unique()) - valid_statuses

    if invalid_statuses:
        raise ValueError(
            f"Invalid statuses found: {invalid_statuses}"
        )

    return True

def validate_resolution_times(df):

    # Check for negative resolution times
    negative_times = df["resolution_time_minutes"] < 0

    if negative_times.any():
        raise ValueError("Negative resolution times found")

    # Identify resolved and unresolved tickets
    resolved_tickets = df["status"].isin(RESOLVED_STATUSES)
    unresolved_tickets = df["status"].isin(UNRESOLVED_STATUSES)

    # Resolved tickets must have resolution times
    missing_times = (
        resolved_tickets &
        df["resolution_time_minutes"].isnull()
    )

    if missing_times.any():
        raise ValueError("Resolved tickets have missing resolution times")

    # Unresolved tickets must not have resolution times
    unexpected_times = (
        unresolved_tickets &
        df["resolution_time_minutes"].notnull()
    )

    if unexpected_times.any():
        raise ValueError("Unresolved tickets have resolution times")

    return True

def validate_timestamps(df):

    # Check missing creation dates
    if df["created_at"].isnull().any():
        raise ValueError("Missing ticket creation timestamps")

    # Identify resolved and unresolved tickets
    resolved_tickets = df["status"].isin(RESOLVED_STATUSES)
    unresolved_tickets = df["status"].isin(UNRESOLVED_STATUSES)

    # Resolved tickets must have resolution dates
    missing_dates = (
        resolved_tickets &
        df["resolved_at"].isnull()
    )

    if missing_dates.any():
        raise ValueError("Resolved tickets have missing resolution dates")

    # Unresolved tickets must not have resolution dates
    unexpected_dates = (
        unresolved_tickets &
        df["resolved_at"].notnull()
    )

    if unexpected_dates.any():
        raise ValueError("Unresolved tickets have resolution dates")

    # Resolution dates cannot occur before creation dates
    invalid_dates = (
        df["resolved_at"].notnull() &
        (df["resolved_at"] < df["created_at"])
    )

    if invalid_dates.any():
        raise ValueError(
            "Resolution timestamp occurs before creation timestamp"
        )

    return True

def validate_boolean_values(df):

    if df["reopened"].isnull().any():
        raise ValueError("Missing values found in reopened column")

    return True

def validate_categories(df):

    valid_categories = {
        "Identity and Access", "Application Operations", 
        "Network", "Infrastructure", "End User Computing",
        "Collaboration Services", "Database"
    }

    valid_incident_types = {
        "Password reset", "Application service stopped", "Network connectivity issue",
        "Disk space threshold exceeded", "VPN access failure", "Software installation request",
        "Email delivery issue", "Multi-factor authentication issue", "High CPU utilisation",
        "Account locked", "Database connection failure", "API response latency"
    }

    valid_environments = {
       "Test", "Development", "Production"
    }

    categorical_columns = {
        "category": valid_categories,
        "incident_type": valid_incident_types,
        "environment": valid_environments
    }

    for column, valid_values in categorical_columns.items():

        invalid_values = set(df[column].unique()) - valid_values

        if invalid_values:
            raise ValueError(
                f"Invalid values in {column}: {invalid_values}"
            )

    return True

def validate_tickets(df):

    validate_columns(df)
    validate_missing_values(df)
    validate_ticket_ids(df)
    validate_priorities(df)
    validate_status(df)
    validate_resolution_times(df)
    validate_timestamps(df)
    validate_boolean_values(df)
    validate_categories(df)

    print("All data validation checks passed!!!")

    return True