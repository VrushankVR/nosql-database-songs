# dynamodb_songs.py
# Loads the songs.csv dataset into DynamoDB Songs table
# Pre-requisite: Songs table must already exist with SongID (String) as partition key

import boto3
import csv
from decimal import Decimal

def get_table(dynamodb):
    table = dynamodb.Table("Songs")
    print("Using existing Songs table")
    return table

def load_csv(table):
    print("Loading CSV data...")
    with open("songs.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            item = {}
            for key, value in row.items():
                if value == "" or value is None:
                    continue
                # convert numbers to Decimal
                try:
                    if value.isdigit():
                        item[key] = Decimal(value)
                    else:
                        try:
                            float_val = float(value)
                            item[key] = Decimal(str(float_val))
                        except Exception:
                            item[key] = value
                except Exception:
                    item[key] = value

            # must contain SongID
            if "SongID" not in item:
                print("Skipping row, missing SongID:", row)
                continue
            table.put_item(Item=item)
    print("CSV upload complete")

if __name__ == "__main__":
    dynamodb = boto3.resource("dynamodb", region_name="us-east-2")
    table = get_table(dynamodb)
    load_csv(table)
