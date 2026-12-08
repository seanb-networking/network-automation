# FMC API – Firewall Configuration Automation

## Overview

A Python automation script using the Cisco Secure Firewall Management Center (FMC) REST API to automate the creation and configuration of firewall objects for a specified client. Using user input, the script configures various objects, a NAT rule, pre-set access control policy rules and an FTD subinterface.

The script uses FMC API authentication and token-based requests to interact with the management centre.

## Features

- **Authentication:** FMC REST API authentication and token handling using `getpass`.
- **Network Objects:** Automated creation of host and network objects from user input.
- **Security Zones:** Creation of a security zone for the specified client.
- **NAT Configuration:** Creation of a manual NAT rule using the provided private and public IP addresses.
- **Access Control Policies:** Creation of an ACP category and pre-set access rules.
- **Subinterfaces:** Automated FTD subinterface creation, including VLAN assignment and static IPv4 configuration.

## Technologies

- Python 3
- Cisco Secure Firewall Management Center (FMC) REST API
- Cisco Secure Firewall Threat Defense (FTD)
- Requests
- JSON

## Requirements

- Python 3
- FMC management access and API permissions
- Compatible FTD device managed by FMC
- Python Requests library

Install dependencies:

```bash
pip install requests
```

## Configuration

Before running the script, configure the FMC hostname, relevant redacted UUIDs, device UUID and interface details.

The script prompts for client-specific network information and FMC credentials at runtime.

## Notes

This script was developed and tested in a lab environment. Certain identifiers and interface details are examples and must be adapted to the target FMC environment.

This is a portfolio project demonstrating practical Python-based network automation and FMC REST API integration.
