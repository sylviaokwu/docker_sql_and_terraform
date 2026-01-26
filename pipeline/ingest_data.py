#!/usr/bin/env python
# coding: utf-8

import click
import pandas as pd
import pyarrow.parquet as pq
import fsspec
from sqlalchemy import create_engine

@click.command()
@click.option('--pg-user', default='root', help='PostgreSQL user')
@click.option('--pg-pass', default='root', help='PostgreSQL password')
@click.option('--pg-host', default='localhost', help='PostgreSQL host')
@click.option('--pg-port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg-db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--year', default=2025, type=int, help='Year of the data')
@click.option('--month', default=1, type=int, help='Month of the data')
@click.option('--target-table', default='green_taxi_trips', help='Base target table name (month/year will be appended)')
@click.option('--batch-size', default=100_000, type=int, help='Number of rows per batch for SQL insertion')
def run(pg_user, pg_pass, pg_host, pg_port, pg_db, year, month, target_table, batch_size):
    """Ingest NYC taxi PARQUET data into PostgreSQL database in batches."""

    # Construct remote Parquet URL
    url = (
        f"https://d37ci6vzurychx.cloudfront.net/trip-data/"
        f"green_tripdata_{year}-{month:02d}.parquet"
    )

    # Build month-year–tagged table name
    table_name = f"{target_table}_{year}_{month:02d}"

    # Create SQLAlchemy engine
    engine = create_engine(
        f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}'
    )

    print(f"Opening remote Parquet file from {url}")
    with fsspec.open(url, 'rb') as f:
        table = pq.ParquetFile(f)
        
        print(f"Ingesting data into Postgres table: {table_name}")
        for i, batch in enumerate(table.iter_batches(batch_size=batch_size)):
            df_batch = batch.to_pandas()
            df_batch.to_sql(
                name=table_name,
                con=engine,
                if_exists='append' if i > 0 else 'replace',
                index=False
            )
            print(f"Inserted batch {i+1} with {len(df_batch)} rows")

    print("Ingestion complete ✅")

if __name__ == '__main__':
    run()
