import os
import json
from typing import Dict, Any
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from src.database import get_database_schema
from src.tools import execute_sql_query, generate_multi_chart_dashboard

load_dotenv()

def get_llm():
    """Returns local Ollama LLM client."""
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    model_name = os.getenv("OLLAMA_MODEL", "qwen3-vl:4b")
    return ChatOpenAI(base_url=base_url, api_key="ollama", model=model_name, temperature=0.1)

def run_text_to_sql_agent(user_query: str, max_retries: int = 3) -> Dict[str, Any]:
    """
    Executes ReAct Text-to-SQL agent loop with autonomous self-correction and multi-chart dashboard creation.
    """
    llm = get_llm()
    schema = get_database_schema()
    
    sql_prompt = f"""
    You are an expert SQL Data Engineer. Translate this user question into a valid DuckDB SQL query.
    
    Database Schema:
    {schema}
    
    User Question: {user_query}
    
    Return ONLY valid SQL text. Do NOT wrap in markdown or explain.
    """
    
    attempt = 0
    current_prompt = sql_prompt
    last_error = None
    
    while attempt < max_retries:
        attempt += 1
        response = llm.invoke(current_prompt)
        generated_sql = response.content.strip().strip("```sql").strip("```").strip()
        
        success, result = execute_sql_query(generated_sql)
        
        if success:
            df_res = result
            # Generate comprehensive multi-chart dashboard HTML
            dashboard_path = generate_multi_chart_dashboard(df_res, dashboard_title=user_query)
            return {
                "success": True,
                "generated_sql": generated_sql,
                "data_preview": df_res.to_dict(orient="records"),
                "chart_path": dashboard_path,
                "retries": attempt - 1,
                "error": None
            }
        else:
            last_error = result
            current_prompt = f"""
            The previous SQL query failed with an error. Fix the query autonomously.
            
            Failed SQL: {generated_sql}
            Error Message: {last_error}
            Database Schema: {schema}
            User Question: {user_query}
            
            Return ONLY the corrected valid DuckDB SQL query.
            """
            
    return {
        "success": False,
        "generated_sql": None,
        "data_preview": [],
        "chart_path": None,
        "retries": attempt,
        "error": last_error
    }