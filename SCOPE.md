# Week 1 Lab Scope Statement — IoT Security Onboarding Lab

**Tester Name:** Tushar  
**Date:** December 16, 2026  
**Environment:** Local Docker Lab (onboarding-lab_labnet)  

---

## 1. Objective & In-Scope Systems
The purpose of this Week 1 lab is to deploy, configure, and verify an encrypted MQTT-based IoT telemetry pipeline in an isolated local environment. Testing is strictly limited to the following local containers and components:
* **MQTT Broker (mosquitto.lab):** Eclipse Mosquitto running on port 8883 with TLS v1.3 encryption and password authentication enabled.
* **Public Key Infrastructure (pki/):** Locally generated self-signed Root CA (ca.crt) and broker server certificate (server.crt).
* **IoT Platform (	hingsboard):** Local ThingsBoard instance (http://localhost:8080) configured with the Onboarding Lab tenant, Lab Sensor Profile, and virtual device Sim Sensor 1.
* **Simulated Device (device-sim/simulator.py):** Python paho-mqtt client generating synthetic temperature and humidity readings.
* **Network Capture (experiments/tls_capture.pcap):** Packet capture of port 8883 traffic within the isolated Docker bridge network to verify TLS handshake and payload confidentiality.

---

## 2. Out-of-Scope Systems
The following assets and activities are explicitly **out of scope**:
* Any external, cloud-hosted, or production IoT brokers, ThingsBoard instances, or third-party servers.
* Host machine interfaces outside the isolated onboarding-lab_labnet Docker network, local Wi-Fi/LAN traffic, or internet-facing services.
* Denial-of-Service (DoS), stress testing, or unauthorized exploitation attempts against external infrastructure.

---

## 3. Rules of Engagement & Safety Constraints
1. **No Production Systems:** All testing is confined exclusively to local Docker containers running on the host workstation.
2. **No Real User Data:** Only synthetic, randomly generated telemetry values (	emperature and humidity) and dummy lab credentials (labuser) are used. No personally identifiable information (PII) or live sensor data is processed.
3. **Network Isolation:** All traffic remains within the local Docker bridge network (onboarding-lab_labnet) and localhost bindings.
4. **Secret Management:** Private keys (ca.key, server.key) and broker password hashes (roker/passwd) are excluded from version control and never committed to GitHub.

---

## 4. Sign-Off
By signing below, I confirm that all Week 1 lab activities adhere strictly to the scope and rules defined above.

**Signed:** Tushar  
**Date:** December 16, 2026  
