
# Network Automation

A collection of Python scripts developed for automating general networking tasks, configuration and administration.

The repository is organised into two categories:

## Repository Structure

```text
network-automation/
│
├── CLI/
│   └── Scripts for network device automation
│
├── API/
│   └── Scripts for API-based network automation
│
└── README.md
```

### CLI – Command-Line Automation

Scripts that automate network device configuration and administration through command-line interfaces (CLI).

- SSH-based device connectivity
- Configuration management and deployment
- Automated command execution
- Device information gathering

**Technologies:** Python, Netmiko, Paramiko, SSH

### API – API-Based Automation

Scripts that interact with network management platforms and infrastructure through REST APIs.

- Automated configuration and administration
- API-based device and infrastructure management
- Data retrieval and processing
- Integration with network management platforms

**Technologies:** Python, REST APIs, HTTP requests, JSON

## Usage

Each directory contains individual scripts with their own instructions and requirements where applicable.

Scripts are intended for testing and use in controlled lab environments or appropriately authorised network infrastructure. Review configuration variables and target devices before execution.

Some scripts include interactive confirmation prompts before applying changes, allowing commands and intended actions to be reviewed before execution.

## Purpose

This repository serves as a practical portfolio of network automation projects, demonstrating Python scripting, network device management, API integration and automation techniques.
