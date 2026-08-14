from netscope.ping_check import ping_host

target = input("Enter domain or IP: ").strip()

if ping_host(target):
    print(f"[SUCCESS] {target} is reachable")
else:
    print(f"[FAILED] {target} is not reachable")