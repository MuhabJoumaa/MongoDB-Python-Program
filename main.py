import pymongo


def select(database, collection, filter_query=None):
    if filter_query is None:
        filter_query = {}
    print(list(database[collection].find(filter_query)))


def update(database, collection, filter_query, update_query):
    result = database[collection].update_one(filter_query, update_query)
    print(f"Modified {result.modified_count} documents.")


def insert(database, collection, document):
    result = database[collection].insert_one(document)
    print(f"Inserted document ID: {result.inserted_id}.")


def delete(database, collection, filter_query):
    result = database[collection].delete_one(filter_query)
    print(f"Deleted {result.deleted_count} documents.")


def main():
    client = pymongo.MongoClient("mongodb://localhost:27017")
    database = client["testDB"]
    collections = ["users", "coupons", "promotions"]
    filter_query = {}
    update_query = {}
    document = {}
    for collection in collections:
        print(f"Collection: {collection}\n")
        # Insert
        print("Insert:")
        if collection == "users":
            document = {"name": "John Smith", "email": "johnsmith@gmail.com"}
        elif collection == "coupons":
            document = {"code": "SAVE-ABC", "discount_percentage": 10, "expiration_date": "2024-12-31"}
        elif collection == "promotions":
            document = {"name": "Summer Sale", "start_date": "2024-06-01", "end_date": "2024-08-31",
                        "discount_amount": 50}
        insert(database, collection, document)
        print()
        print(f"Collection {collection} after inserting:")
        select(database, collection)
        print()
        # Select
        print("Select:")
        select(database, collection)
        print()
        # Update
        print("Update:")
        if collection == "users":
            filter_query = {"name": "John Smith"}
            update_query = {"$set": {"email": "john_smith@outlook.com"}}
        elif collection == "coupons":
            filter_query = {"code": "SAVE-ABC"}
            update_query = {"$set": {"discount_percentage": 15}}
        elif collection == "promotions":
            filter_query = {"name": "Summer Sale"}
            update_query = {"$set": {"discount_amount": 75}}
        update(database, collection, filter_query, update_query)
        print()
        print(f"Collection {collection} after updating:")
        select(database, collection)
        print()
        # Delete
        print("Delete:")
        if collection == "users":
            filter_query = {"name": "John Smith"}
        elif collection == "coupons":
            filter_query = {"code": "SAVE-ABC"}
        elif collection == "promotions":
            filter_query = {"name": "Summer Sale"}
        delete(database, collection, filter_query)
        print()
        print(f"Collection {collection} after deleting:")
        select(database, collection)
        print()
        print("----------------\n")


if __name__ == "__main__":
    main()
