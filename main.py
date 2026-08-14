from netscope.http_check import check_http
from netscope.port_scan import scan_ports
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

    # Port scan
    console.print("\n[bold cyan]Port Scan[/bold cyan]")

    for port, service, status in scan_ports(target):
        color = "green" if status == "OPEN" else "red"
        console.print(f"[{color}]{port:5} {service:12} {status}[/{color}]")

    # HTTP check
    console.print("\n[bold cyan]HTTP Check[/bold cyan]")

    http_result = check_http(target)

    status = http_result["status_code"]
    status_color = "green" if status == 200 else "yellow"

    console.print(f"URL: {http_result['url']}")
    console.print(f"Status Code: [{status_color}]{status}[/{status_color}]")
    console.print(f"Server: {http_result['server']}")


if __name__ == "__main__":
    main()