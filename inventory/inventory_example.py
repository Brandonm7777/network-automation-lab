routers = [
    {
        "name": "Router1",
        "device_type": "cisco_xe",
        "host": "192.168.1.10",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
        "expected_interfaces": ["Ethernet0/0", "Ethernet0/1", "Ethernet0/2", "Loopback1"]
    },
    {
        "name": "Router2",
        "device_type": "cisco_xe",
        "host": "10.255.0.2",
        "username": "YOUR_USERNAME",
        "password": "YOUR_PASSWORD",
        "secret": "YOUR_ENABLE_SECRET",
        "expected_interfaces": ["Ethernet0/0", "Ethernet0/1", "Loopback1"]
    }
]