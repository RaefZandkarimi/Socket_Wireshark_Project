# Network Messenger Implementation and Wireshark Traffic Analysis

This repository contains the source code, network artifacts, and traffic analysis for the Computer Networks course project.

---

## Student Information
* **Name:** Raef Zandkarimi
* **Student ID:** 40217023139
* **Course Instructor:** Dr. Sadoon Azizi
* **Project Type:** Individual

---

## Project Structure
* `src/`: Contains the socket source code for both server and client.
* `captures/`: Contains the network analysis files.
  * `phase1.pcapng`: The raw Wireshark loopback traffic capture for Phase 1.
  * `wireshark_phase1.png`: The annotated screenshot highlighting the network phases for Phase 1.

---

## Traffic Analysis Report (Phase 1)

The socket scripts were executed concurrently on the local loopback interface (127.0.0.1:8080). The generated traffic was captured using Wireshark, yielding the following analytical results:

### 1. TCP 3-Way Handshake
Based on the documented screenshot, the first three packets demonstrate the standard connection establishment sequence:
* **Packet 1059 (SYN):** The client initiates the connection from its dynamic port to the server's static port 8080.
* **Packet 1060 (SYN, ACK):** The server acknowledges the client's request and synchronizes its own connection parameters.
* **Packet 1061 (ACK):** The client sends the final acknowledgment, transitioning the connection state to ESTABLISHED.

### 2. Client Port Analysis (Ephemeral Port)
While the server binds to the fixed port 8080, the client communicates through port 62435. This is an Ephemeral Port assigned dynamically by the operating system from its free outbound dynamic port range. This automation ensures that the client connection does not conflict with any other active network processes on the system.

### 3. Data Transfer Phase
* **Packets 1062 - 1065:** The textual message payload ("Hello Server!") sent by the client application layer and the corresponding server reply are exchanged during this phase, characterized by the active [PSH, ACK] TCP flags.

### 4. TCP Connection Termination
* **Packets 1066 - 1069:** The graceful teardown of the connection involves a 4-packet exchange. The client and server trade FIN and ACK flags successively. This sequence ensures that all allocated operating system socket resources are released safely.