import os
from netmiko import ConnectHandler
from datetime import datetime

routers = [
    {
        "name": "Router1",
        "device_type": "cisco_xe",
        "host": "192.168.1.10",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
    {
        "name": "Router2",
        "device_type": "cisco_xe",
        "host": "10.255.0.2",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
    {
        "name": "Router3",
        "device_type": "cisco_xe",
        "host": "10.255.0.3",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
    },
]

output_folder = r"C:\Users\Brandon\Documents\Home Lab\CHAT GPT network automation scripts\Outputs"
os.makedirs(output_folder, exist_ok=True)

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

summary_results = []


def connect_to_router(router):
    device = router.copy()
    device.pop("name", None)

    connection = ConnectHandler(**device)
    connection.enable()
    return connection


def check_ospf(router, connection):
    output = connection.send_command("show ip ospf neighbor")
    bad_states = ["INIT", "EXSTART", "EXCHANGE", "LOADING"]

    if any(state in output for state in bad_states):
        result = f"[{timestamp}] {router['name']}: ALERT - OSPF issue detected"
    else:
        result = f"[{timestamp}] {router['name']}: OSPF is healthy"

    filename = os.path.join(output_folder, f"{router['name']}_ospf_health.txt")

    with open(filename, "w", encoding="utf-8") as file:
        file.write("==== NETWORK HEALTH REPORT ====")
        file.write("\n\n")
        file.write(result)
        file.write("\n\n")
        file.write(output)

    return result

def check_interfaces(router, connection):
    output = connection.send_command("show ip interface brief")
    bad_states = ["administratively down", "down"]

    if any(state in output for state in bad_states):
        result = f"[{timestamp}] {router['name']}: ALERT - Interface issue detected"
    else:
        result = f"[{timestamp}] {router['name']}: Interfaces look healthy"

    filename = os.path.join(output_folder, f"{router['name']}_interface_health.txt")

    with open(filename, "w", encoding="utf-8") as file:
        file.write("==== NETWORK HEALTH REPORT ====")
        file.write("\n\n")
        file.write(result)
        file.write("\n\n")
        file.write(output)

    return result


def backup_config(router, connection):
    output = connection.send_command("show running-config")

    filename = os.path.join(output_folder, f"{router['name']}_running_config_backup.txt")

    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"==== [{timestamp}] {router['name']} BACKUP CONFIG ====")
        file.write("\n\n")
        file.write(output)

    return f"[{timestamp}] {router['name']}: Running config is backed up"

def main():
    for router in routers:
        print(f"\nConnecting to {router['name']} ({router['host']})")

        try:
            connection = connect_to_router(router)

            ospf_result = check_ospf(router, connection)
            interface_result = check_interfaces(router, connection)
            backup_result = backup_config(router, connection)

            connection.disconnect()

            print(ospf_result)
            print(interface_result)
            print(backup_result)

            summary_results.append(ospf_result)
            summary_results.append(interface_result)
            summary_results.append(backup_result)
            summary_results.append("-" * 50)

        except Exception as e:
            error_result = f"{router['name']}: Connection failed - {e}"
            print(error_result)
            summary_results.append(error_result)

    summary_file = os.path.join(output_folder, "network_health_summary.txt")

    with open(summary_file, "w", encoding="utf-8") as file:
        file.write(f"===== [{timestamp}] NETWORK HEALTH REPORT ======")
        file.write("\n\n")
        file.write("-" * 50)
        file.write("\n\n")
        file.write("\n".join(summary_results))

if __name__ == "__main__":
    main()

