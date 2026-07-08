# Port Scanner (Python)

A fast, lightweight, and efficient TCP port scanner built with Python. This tool helps you identify open services and potential vulnerabilities on target hosts.

## Features
- **Fast Scanning:** Uses a configurable timeout to optimize performance and prevent hanging on closed ports.
- **CLI Arguments:** Supports direct command-line arguments (no interactive inputs needed), making it ideal for automation.
- **Batch Scanning:** Ability to scan multiple IP addresses simultaneously (comma-separated).
- **Colorized Output:** Highlights open ports in green for better readability (powered by `colorama`).

## Prerequisites
Ensure you have Python 3 installed. You can install the required dependencies using:
```bash
git clone https://github.com/rigby721/port_scanner.git
cd port_scanner
pip install -r requirements.txt
python3 port_scan.py 192.168.1.1 1000
