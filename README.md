# Python-Port-Scanner
A fast multi-threaded TCP port scanner in Python — resolves hostnames, detects services, shows a live progress bar, and saves results to a file.

# 🔍 Python Port Scanner

A fast multi-threaded TCP port scanner built from scratch in Python.

## Features
- Accepts any IP address or hostname (e.g. google.com)
- Multi-threaded scanning for maximum speed
- Live progress bar during scan
- Detects common service names (HTTP, SSH, FTP...)
- Saves results automatically to a .txt file

## How to Use
1. Install the required library:
   pip install tqdm

2. Run the scanner:
   python scanner.py

3. Enter the target IP or hostname and port range when prompted.

## Example Output
PORT       SERVICE
-------------------------
135        Windows RPC
445        SMB
902        VMware

## Disclaimer
This tool is for educational purposes and authorized testing only.
Scanning networks without permission is illegal.

## Built With
Python 3 — socket, threading, tqdm
