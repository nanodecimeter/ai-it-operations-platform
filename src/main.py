from ingestion.data_ingestion import load_csv
from ingestion.data_cleaning import clean_tickets
from ingestion.data_validation import (
    validate_columns,
    validate_missing_values,
    validate_ticket_ids,
    validate_priorities,
    validate_tickets
)

def main():

    df = load_csv("data/support_tickets.csv")

    df = clean_tickets(df)

    print("Cleaned dataset shape:", df.shape)

    validate_columns(df)
    validate_missing_values(df)
    validate_ticket_ids(df)
    validate_priorities(df)
    print("Data validation passed!")
    # print("Incident types:", df["incident_type"].unique())
    # print("Categories:", df["category"].unique())
    # print("Environments:", df["environment"].unique())
    validate_tickets(df)



if __name__ == "__main__":
    main()