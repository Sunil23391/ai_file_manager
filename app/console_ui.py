from rich.console import Console
from rich.panel import Panel

console = Console()

def show_banner():
    console.print(
        Panel("[bold cyan]AI File Manager[/bold cyan]\nI can manage your files!", title="System")
    )