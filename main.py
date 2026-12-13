import logging

from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table

from src.database import init_and_seed_db
from src.graph import build_sql_agent_graph

logging.basicConfig(level=logging.WARNING)
console = Console()


def render_results_table(data):
    """Renders tabular SQL results in Rich console."""
    if not data:
        return
    table = Table(title="📊 SQL QUERY RESULTS", show_header=True, header_style="bold magenta")
    for key in data[0]:
        table.add_column(str(key).replace("_", " ").title(), style="cyan")
    for row in data:
        table.add_row(*[str(val) for val in row.values()])
    console.print(table)


def main():
    console.clear()
    console.print(
        Panel.fit(
            "[bold cyan]🤖 Autonomous Database Query & Visualization Agent[/bold cyan]\n"
            "[dim]Powered by LangGraph + DuckDB + Plotly + Local Ollama[/dim]",
            border_style="bright_blue",
        )
    )

    init_and_seed_db()

    user_query = Prompt.ask(
        "\n[bold yellow]Enter your analytical question[/bold yellow]",
        default="What is the total revenue by product category?",
    )

    console.print(
        f"\n🚀 Processing natural language query: [bold green]'{user_query}'[/bold green]\n"
    )

    graph = build_sql_agent_graph()

    with console.status(
        "[bold yellow]Translating Question ➔ Generating SQL ➔ Executing...[/bold yellow]",
        spinner="dots",
    ):
        final_state = graph.invoke({"user_query": user_query, "result": {}})

    res = final_state["result"]

    if res["success"]:
        console.print(
            Panel(
                f"[bold green]{res['generated_sql']}[/bold green]",
                title="🛠️ Generated DuckDB SQL Query",
                border_style="green",
            )
        )
        render_results_table(res["data_preview"])
        console.print(
            f"\n✅ [bold green]Dynamic Plotly Chart generated at:[/bold green] [underline]{res['chart_path']}[/underline]\n"
        )
    else:
        console.print(
            Panel(
                f"[bold red]Failed after {res['retries']} retries. Error: {res['error']}[/bold red]",
                title="❌ Execution Error",
                border_style="red",
            )
        )


if __name__ == "__main__":
    main()
