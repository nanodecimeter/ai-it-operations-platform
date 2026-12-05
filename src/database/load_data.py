
def save_to_database(df, table_name, engine):

    if df.empty:
        raise ValueError("Cannot save an empty DataFrame")

    # Save DataFrame into PostgreSQL
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(f"Successfully saved {len(df)} records to {table_name}")
