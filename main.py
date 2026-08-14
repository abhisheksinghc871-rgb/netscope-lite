from rich.console import Console
from rich.panel import Panel

from netscope.ping_check import ping_host
from netscope.dns_lookup import dns_lookup

console = Console()


def main():
    console.print(Panel.fit("NetScope Lite - Day 1", style="bold cyan"))

    target = input("Enter domain or IP: ").strip()

    console.print("\n[bold]Running checks...[/bold]\n")

    # Ping check
    if ping_host(target):
        console.print(f"[green]✓ {target} is reachable[/green]")
    else:
        console.print(f"[red]✗ {target} is not reachable[/red]")

    # DNS lookup
    ip = dns_lookup(target)
    console.print(f"[yellow]DNS Result:[/yellow] {ip}")


if __name__ == "__main__":
    main()