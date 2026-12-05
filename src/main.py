from ingestion.data_ingestion import load_csv
from ingestion.data_cleaning import clean_tickets
from ingestion.data_validation import (
    validate_columns,
    validate_missing_values,
    validate_ticket_ids,
    validate_priorities,
    validate_tickets
)
from database.connection import create_db_engine
from database.load_data import save_to_database

def main():

    # 1. Load CSV data
    df = load_csv("data/support_tickets.csv")

    # 2. Clean the data
    df = clean_tickets(df)

    print("Cleaned dataset shape:", df.shape)

    # 3. Validate the data
    validate_tickets(df)

    print("Data validation passed!")

    # 4. Create PostgreSQL engine
    engine = create_db_engine()

    # 5. Save validated data to PostgreSQL
    save_to_database(
        df=df,
        table_name="support_tickets",
        engine=engine
    )

    print("Data pipeline completed successfully!")


if __name__ == "__main__":
    main()



if __name__ == "__main__":
    main()