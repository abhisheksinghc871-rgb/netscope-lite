from datetime import datetime
from pathlib import Path


def generate_report(
    target,
    ip,
    port_results,
    http_result,
    ssl_result
):
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")

    report_file = reports_dir / f"report-{target}-{timestamp}.md"

    lines = []

    lines.append(f"# NetScope Lite Report - {target}\n")
    lines.append(f"Generated: {datetime.now()}\n")

    lines.append("## DNS Result\n")
    lines.append(f"- IP Address: **{ip}**\n")

    lines.append("## Port Scan\n")

    for port, service, status in port_results:
        lines.append(f"- {port} ({service}) → **{status}**\n")

    lines.append("\n## HTTP Check\n")
    lines.append(f"- URL: {http_result['url']}\n")
    lines.append(f"- Status Code: **{http_result['status_code']}**\n")
    lines.append(f"- Server: {http_result['server']}\n")

    lines.append("\n## SSL Certificate\n")

    if ssl_result["valid"]:
        lines.append(f"- Expiry Date: **{ssl_result['expiry_date']}**\n")
        lines.append(f"- Days Remaining: **{ssl_result['days_left']}**\n")
    else:
        lines.append(f"- SSL Check Failed: {ssl_result['error']}\n")

    report_file.write_text("\n".join(lines), encoding="utf-8")

    return str(report_file)