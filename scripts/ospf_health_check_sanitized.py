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
    }
]

output_folder = r"C:\Users\Brandon\Documents\Home Lab\CHAT GPT network automation scripts\Outputs"


def ospf_health_check():
    for router in routers:
        try:
            print(f"\nConnecting to {router['name']} {router['host']}\n")

            device = router.copy() #copying each dictionary object into the device varible
            device.pop("name", None) #we remove the 'name' key:value pair or dictionary item from each dictionay object in the 'routers' dictionary

            net_connect = ConnectHandler(**device)#calling the netmiko connecthandler method and asigning it to the net_connect variable
            net_connect.enable() #calling the enable command once we are conencted to the router

            output = net_connect.send_command("show ip ospf neighbor")
            bad_states = ["INIT", "EXSTART", "EXCHANGE", "LOADING"]

            if any(state in output for state in bad_states):
                print(f"{router['name']}: ALERT - OSPF issue detected")
            else:
                print(f"{router['name']}: OSPF is Healthy")

            filename = os.path.join(output_folder, f"{router['name']}_ospf_health_summary.txt" #creating a filename that includes the router's name and the command being sent
            )

            with open(filename, "w", encoding="utf-8") as file:
                file.write(output) #using the with function and the os methods to open the filename as 'file' and copy the output into that file and save it

        except Exception as e:
            print(f"Connection failed: {e}")

if __name__ == "__main__":
    ospf_health_check()



