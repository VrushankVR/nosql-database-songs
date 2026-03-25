# test_crud.py
# DynamoDB CRUD test script — matches the test run shown in screenshots
# Run: python3 test_crud.py | tee crud_test_output.txt

from decimal import Decimal
from dynamodb_api import add_song, get_song, update_song, delete_song, query_by_artist, query_by_genre

print("=== TEST: add S_TEST ===")
add_song("S_TEST", "Test Song", "Test Artist", "TestGenre", "2025-12-02", 0.99)

print("\n=== TEST: get S_TEST ===")
print(get_song("S_TEST"))
print(get_song("S_TEST"))

print("\n=== TEST: update S_TEST price to 1.49 ===")
update_song("S_TEST", price=1.49)
print(get_song("S_TEST"))
print(get_song("S_TEST"))

print("\n=== TEST: query_by_artist('Test Artist') ===")
print(query_by_artist("Test Artist"))

print("\n=== TEST: query_by_genre('TestGenre') ===")
print(query_by_genre("TestGenre"))

print("\n=== TEST: delete S_TEST ===")
delete_song("S_TEST")
print("get after delete:", get_song("S_TEST"))
