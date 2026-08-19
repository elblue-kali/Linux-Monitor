# Linux Login Activity Monitor

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Linux](https://img.shields.io/badge/Linux-Ubuntu%2FDebian-FCC624?style=for-the-badge&logo=linux)
![SOC Tool](https://img.shields.io/badge/Focus-Threat%20Hunting-red?style=for-the-badge)

A real-time Python-based Linux login monitoring script utilizing system wtmp logs to track user authentication events and terminal sessions.

## Features
- Displays the last 5 user login activities.
- Auto-refreshes every 10 seconds.
- Handles graceful shutdown (`Ctrl + C`).

## Requirements
Ensure the `last` command utility is installed on your system:

```bash
sudo apt update && sudo apt install util-linux bsdutils wtmpdb -y
