from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END
from src.agent import run_text_to_sql_agent

class AgentState(TypedDict):
    user_query: str
    result: Dict[str, Any]

def agent_node(state: AgentState) -> AgentState:
    query = state["user_query"]
    res = run_text_to_sql_agent(query)
    state["result"] = res
    return state

def build_sql_agent_graph():
    """Builds stateful LangGraph workflow for Text-to-SQL Agent."""
    workflow = StateGraph(AgentState)
    workflow.add_node("SQL_Agent", agent_node)
    workflow.set_entry_point("SQL_Agent")
    workflow.add_edge("SQL_Agent", END)
    return workflow.compile()