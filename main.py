import os
import typer
from rich import print
from dotenv import load_dotenv

from pipeline import process_complaints

# Load environment variables
load_dotenv()

app = typer.Typer()


@app.command()
def main(
    data_dir: str = typer.Argument(..., help="Directory containing complaint text files"),
    question: str = typer.Option("Summarize the complaints", help="Question to answer about the complaints"),
):
    """Process complaint files and answer questions using AI agents."""
    # Get API key
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("[red]Error: OPENAI_API_KEY not found in environment[/red]")
        raise typer.Exit(1)
    
    print(f"[blue]Processing complaints from {data_dir}[/blue]")
    print(f"[blue]Question: {question}[/blue]")
    
    try:
        result = process_complaints(data_dir, question, api_key)
        
        print("\n[green]Results:[/green]")
        print(f"Files processed: {result['files_processed']}")
        
        if result['data_issues']:
            print("\n[yellow]Data quality issues:[/yellow]")
            for issue in result['data_issues']:
                print(f"- {issue}")
        
        if result['plots']:
            print("\n[green]Generated plots:[/green]")
            for plot_type, path in result['plots'].items():
                print(f"- {plot_type}: {path}")
        
        print("\n[green]Answer:[/green]")
        print(result['answer'])
        
    except Exception as e:
        print(f"[red]Error: {e}[/red]")
        raise typer.Exit(1)


if __name__ == "__main__":
    app()