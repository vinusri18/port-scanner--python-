# Project Report: Port Scanner (Python)

## Objective
To build a basic Python tool that identifies open TCP ports on the local computer and introduces the concept of network services.

## Tools and Technologies
- Python 3
- `socket` standard-library module
- `datetime` standard-library module

## Working Principle
1. The program accepts a loopback target only.
2. It chooses common TCP ports or validates a small custom port range.
3. A TCP socket attempts to connect to each selected port with a short timeout.
4. A successful connection is marked open.
5. The program prints the port number and service name, when available.

## Result
The program completes a local-only scan and lists the TCP ports that accept connections. Results depend on the services running on the user's computer.

## Conclusion
This project demonstrates Python socket programming, TCP ports, connection timeouts, and basic network-service discovery in a restricted, safe environment.
