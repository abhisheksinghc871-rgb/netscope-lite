from netscope.report_generator import generate_report
from netscope.ssl_check import check_ssl_expiry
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

    port_results = scan_ports(target)

    for port, service, status in port_results:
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

    # SSL check
    console.print("\n[bold cyan]SSL Certificate[/bold cyan]")

    ssl_result = check_ssl_expiry(target)

    if ssl_result["valid"]:
        color = "green" if ssl_result["days_left"] > 30 else "yellow"

        console.print(
            f"[green]Valid Certificate[/green]"
        )
        console.print(
            f"Expiry Date: {ssl_result['expiry_date']}"
        )
        console.print(
            f"Days Remaining: [{color}]{ssl_result['days_left']}[/{color}]"
        )
    else:
        console.print(
            f"[red]SSL Check Failed:[/red] {ssl_result['error']}"
        )

    # Generate report
    report_path = generate_report(
        target=target,
        ip=ip,
        port_results=port_results,
        http_result=http_result,
        ssl_result=ssl_result
    )

    console.print(
        f"\n[bold green]Report saved:[/bold green] {report_path}"
    )

if __name__ == "__main__":
    main()