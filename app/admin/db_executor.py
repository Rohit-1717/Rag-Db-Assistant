from app.db.mongodb import db

def execute_mongo_query(query: dict):
    collection_name = query["collection"]
    operation = query.get("operation", "find")
    filter_query = query.get("filter", {})
    projection = query.get("projection", {})
    limit = query.get("limit", 10)

    collection = db[collection_name]

    if operation == "count":
        result = collection.count_documents(filter_query)
        return {"count": result}

    elif operation == "find":
        cursor = collection.find(filter_query, projection).limit(limit)
        return list(cursor)

    elif operation == "aggregate":
        pipeline = query.get("pipeline", [])
        result = list(collection.aggregate(pipeline))
        return result

    else:
        raise ValueError("Unsupported operation")
