from app.admin.ai_query_planner import generate_mongo_query
from app.admin.db_executor import execute_mongo_query
from app.admin.ai_answer_formatter import format_answer

def run_admin_ai(user_query: str):
    mongo_query = generate_mongo_query(user_query)
    db_result = execute_mongo_query(mongo_query)
    final_answer = format_answer(user_query, db_result)
    return final_answer
