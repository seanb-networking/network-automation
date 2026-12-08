# Network Device Management CLI

## Overview

A Python-based CLI tool using Netmiko to connect to and manage multiple network devices. Provides a menu-driven interface for common network administration and configuration tasks across Cisco IOS, NX-OS and FTD devices.

## Features

- **Device Connectivity:** SSH/Telnet connectivity to multiple network devices using Netmiko.
- **Authentication:** Runtime password input using `getpass`, with authentication checking.
- **TFTP Backups:** Automated configuration backup workflow across multiple switches.
- **VLAN Configuration:** Create VLANs across multiple switches.
- **Trunk Configuration:** Retrieve and display trunk ports on each switch, allowing the user to select multiple interfaces using comma-separated input. The script then displays the proposed configuration commands and requests confirmation before applying them.
- **Interface Information:** Retrieve and display interface status across multiple devices.
- **Firewall Management:** FTD failover status checking and interactive command menu, with commands directed to the active firewall.

## Technologies

- Python 3
- Netmiko
- Cisco IOS
- Cisco NX-OS
- Cisco Firepower Threat Defense (FTD)

## Requirements

- Python 3
- Network connectivity to target devices
- Appropriate device credentials and privileges
- Netmiko

Install dependencies:

```bash
pip install netmiko
```

## Configuration

Device hostnames/IP addresses, device types and usernames are configured within the script.

Passwords are requested at runtime using `getpass`.

## Notes

Developed for network administration and automation in a lab/operational environment. Device inventory and configuration details must be adapted to the target environment.

Interactive confirmation prompts are used before applying selected trunk configuration changes, allowing commands to be reviewed before execution.
