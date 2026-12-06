from ingestion.data_ingestion import load_csv
from ingestion.data_cleaning import clean_tickets
from ingestion.data_validation import validate_tickets
from database.connection import create_db_engine
from database.load_data import save_to_database
from analytics.incident_analysis import (
    load_support_tickets,
    get_incident_frequency,
    get_resolution_time_analysis,
    get_reopened_analysis
)

def main():
    
    # 4. Create PostgreSQL engine
    engine = create_db_engine()

    try:


        # 1. Load CSV data
        df = load_csv("data/support_tickets.csv")

        # 2. Clean the data
        df = clean_tickets(df)

        print("Cleaned dataset shape:", df.shape)

        # 3. Validate the data
        validate_tickets(df)

        print("Data validation passed!")



        # 5. Save validated data to PostgreSQL
        save_to_database(
            df=df,
            table_name="support_tickets",
            engine=engine
        )

        print("Data pipeline completed successfully!")


        df = load_support_tickets(engine)

        frequency = get_incident_frequency(df)

        print("\nIncident Frequency Analysis:")

        print(frequency)

        resolution_analysis = get_resolution_time_analysis(df)

        print("\nResolution Time Analysis:")
        print(resolution_analysis)

        reopened_analysis = get_reopened_analysis(df)
        print("\n Reopened Analysis")
        print(reopened_analysis)
    finally:
        engine.dispose()



if __name__ == "__main__":
    main()
