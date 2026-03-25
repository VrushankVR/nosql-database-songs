# dynamodb_api.py
# DynamoDB CRUD operations for the Music Store
# Runs on EC2 with boto3 and AWS IAM role attached

import boto3
from decimal import Decimal

dynamodb = boto3.resource("dynamodb", region_name="us-east-2")
table = dynamodb.Table("Songs")


def add_song(song_id, title, artist, genre, release_date, price):
    table.put_item(Item={
        "SongID": song_id,
        "Title": title,
        "Artist": artist,
        "Genre": genre,
        "ReleaseDate": release_date,
        "Price": Decimal(str(price))
    })
    print(f"Added song {song_id} - {title}")


def get_song(song_id):
    response = table.get_item(Key={"SongID": song_id})
    return response.get("Item")


def update_song(song_id, price=None, genre=None):
    update_expr = []
    expr_values = {}
    if price is not None:
        update_expr.append("Price = :p")
        expr_values[":p"] = Decimal(str(price))
    if genre is not None:
        update_expr.append("Genre = :g")
        expr_values[":g"] = genre
    if not update_expr:
        return
    table.update_item(
        Key={"SongID": song_id},
        UpdateExpression="SET " + ", ".join(update_expr),
        ExpressionAttributeValues=expr_values
    )
    print(f"Updated song {song_id}")


def delete_song(song_id):
    table.delete_item(Key={"SongID": song_id})
    print(f"Deleted song {song_id}")


def query_by_artist(artist):
    from boto3.dynamodb.conditions import Attr
    response = table.scan(FilterExpression=Attr("Artist").eq(artist))
    items = response.get("Items", [])
    print(f"Songs by {artist}:")
    print(items)
    return items


def query_by_genre(genre):
    from boto3.dynamodb.conditions import Attr
    response = table.scan(FilterExpression=Attr("Genre").eq(genre))
    items = response.get("Items", [])
    print(f"Songs in genre {genre}:")
    print(items)
    return items


if __name__ == "__main__":
    # Demo: add a song, query, update, delete
    add_song("S011", "Levitating", "Dua Lipa", "Pop", "2020-10-01", 1.29)
    print(get_song("S011"))
    update_song("S011", price=1.49)
    query_by_artist("Dua Lipa")
    query_by_genre("Pop")
    delete_song("S011")
