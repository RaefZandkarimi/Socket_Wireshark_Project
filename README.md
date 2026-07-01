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
* `src/`: Contains the socket source code organized by phase.
  * `phase1/`: Source code for phase 1.
  * `phase2/`: Source code for phase 2.
  * `phase3/`: Source code for phase 3 (Broadcast/Relay).
* `captures/`: Contains the network analysis files.
  * `phase1.pcapng` / `phase2_traffic.pcapng` / `phase3_capture.pcapng`: The raw Wireshark loopback traffic captures.
  * `wireshark_phase1.png`: Annotated screenshot for Phase 1.
  * `phase2_tcp_analysis.png`: Annotated screenshot for Phase 2 TCP parameter analysis.
  * `phase2_payload_analysis.png`: Annotated screenshot for Phase 2 payload verification.
  * `phase3_traffic_overview.png`: Broadcast traffic flow overview.
  * `phase3_server_logs.png`: Server relay terminal logs.
  * `phase3_client_interaction.png`: Terminal output for client-to-client interaction.
  * `phase3_packet_payload_details.png`: Detailed packet payload analysis.
  * `phase3_overhead_proof.png`: Overhead calculation evidence.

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

---

## Traffic Analysis Report (Phase 2)

### 1. Implementation
The server was upgraded to support multiple concurrent clients using Python's `threading` module. Each client connection is handled in a separate thread, ensuring the server remains responsive. `SO_REUSEADDR` was implemented to ensure rapid port availability.

### 2. Network Analysis (Wireshark)
We captured the loopback traffic to analyze multi-client handshake and connection management.
- **Filtering:** The traffic was isolated using the filter: `tcp.port == 8080`.
- **Observation:** As seen in the capture, the server successfully managed two distinct client sessions simultaneously (Source Ports: 53171 and 53175).

#### Key TCP Parameters:
The following parameters were extracted from the `SYN` packets to analyze connection capabilities:
- **MSS (Maximum Segment Size):** 65495 bytes
- **Window Size:** 65535 bytes

![TCP Analysis](captures/phase2_tcp_analysis.png)

#### Payload Verification:
The `PSH` (Push) flag was observed in packet 1208, indicating that the client requested the immediate delivery of data. The payload "Hello from Client!" was verified in the hex/ASCII view.

![Payload Analysis](captures/phase2_payload_analysis.png)

---

## Traffic Analysis Report (Phase 3)

### 1. Implementation
The server was upgraded to implement a **Broadcast (Relay) Mechanism**. In this phase, the server receives messages from any connected client and relays them to all other active clients, enabling group chat functionality. The client application was also updated to include an `exit` command to gracefully handle connection termination.

### 2. Broadcast Mechanism Analysis
The Wireshark capture reveals the relay process: once a client sends a message, the server receives the packet and immediately forwards it to other connected clients.

![Traffic Overview](captures/phase3_traffic_overview.png)

* **Server Logs:** The terminal output demonstrates the server's capability to track multiple client connections and log the relayed messages.
    ![Server Logs](captures/phase3_server_logs.png)
* **Client Interaction:** Terminal windows show the broadcast propagation, where Client 1 sends a message and Client 2 receives it in real-time.
    ![Client Interaction](captures/phase3_client_interaction.png)

### 3. Packet Payload Analysis
Using the `tcp.port == 8080` filter, we isolated the communication between the client and the broadcast server. The packet `4265` shows the client sending a message, with the source port `62639` and destination port `8080`.

![Packet Payload Details](captures/phase3_packet_payload_details.png)

### 4. Overhead Calculation
To analyze the network overhead, we examined the packet metadata for a simple text message ("Hi").

![Overhead Proof](captures/phase3_overhead_proof.png)

**Calculations:**
* **Total Frame Size:** 58 bytes
* **Payload Size:** 2 bytes
* **Overhead Size (Headers):** 56 bytes (58 - 2)

**Percentage Calculation:**
(Overhead Size / Total Frame Size) * 100 = (56 / 58) * 100 = 96.55%

This analysis demonstrates that for very small payloads, the encapsulation headers (TCP/IP) constitute approximately 96.55% of the total bandwidth consumption, confirming that small payloads result in a high overhead ratio in network communication.