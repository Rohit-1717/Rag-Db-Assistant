from app.db.mongodb import workers_collection

print("Documents count:", workers_collection.count_documents({}))
