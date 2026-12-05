from ingestion.data_ingestion import load_csv
from ingestion.data_cleaning import clean_tickets

def main():

    df = load_csv("data/support_tickets.csv")

    df = clean_tickets(df)

    print("Cleaned dataset shape:", df.shape)


if __name__ == "__main__":
    main()