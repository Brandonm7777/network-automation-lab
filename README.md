# Network Automation Lab

## Overview

This project is a hands-on network automation lab built using Cisco CML, IOS-XE routers, Python, and Netmiko.

The goal of this lab is to move beyond manual network validation by using Python scripts to check routing health, validate interface status, and back up router configurations.

## Lab Topology

The lab currently includes:

- 3 Cisco IOS-XE routers
- OSPF area 0
- Point-to-point routed links
- Loopback interfaces
- Default route propagation
- Management access from a workstation

## Technologies Used

- Cisco CML
- Cisco IOS-XE
- OSPF
- Python
- Netmiko
- Proxmox
- Git / GitHub

## Current Features

- Multi-router SSH automation
- OSPF neighbor health validation
- Expected interface validation
- Running configuration backup
- Timestamped network health summaries
- Output files organized by category

## Scripts

### network_health_tool.py

Runs the full health check workflow:

- Connects to each router
- Checks OSPF neighbor state
- Validates expected interfaces
- Backs up running configs
- Generates a summary report

### ospf_health_check.py

Checks OSPF neighbor states and alerts on unhealthy states such as:

- INIT
- EXSTART
- EXCHANGE
- LOADING

### interface_health_check.py

Checks expected interfaces and alerts if any required interface is down.

### backup_running_config.py

Backs up router running configurations.

## Failure Testing

Failure scenarios tested:

- Interface shutdown
- OSPF adjacency loss
- Interface health alert detection

## Lessons Learned

This lab helped reinforce:

- OSPF neighbor formation
- DR/BDR behavior
- Route propagation
- Default route origination
- Network validation using automation

## Roadmap

Planned improvements:

- Move credentials to environment variables
- Improve parsing logic
- Add structured JSON reports
- Add email or Slack-style alerts
- Add GitHub Actions linting
- Expand topology with VLANs and switching


<img width="2551" height="1241" alt="image" src="https://github.com/user-attachments/assets/ba701ff3-2c5f-434f-b7fd-fa567243864a" />
