# Project Sovereign Alpha by AgenThink

**A Free, Open-Source Infrastructure Tool to Unlock the GCC's "Dark Compute"**

![AgenThink Logo](https://i.imgur.com/C6QhY5E.png)  <!-- Replace with actual logo URL -->

Welcome to **Project Sovereign Alpha**, a free open-source infrastructure tool from [AgenThink](https://www.agenthink.com). Our mission is to illuminate and democratize the vast, underutilized pools of sovereign compute power across the GCC — what we call "Dark Compute."

This repository provides a production-ready framework for building a **decentralized compute brokerage engine**, enabling regional developers, data centers, and enterprises to monetize their idle GPU resources and access sovereign AI capabilities on demand.

---

## The Vision: A Sovereign Token Exchange

This tool is the first step towards the **AgenThink Sovereign Token Exchange (ASTX)**. We envision a future where sovereign compute power is a liquid, tradable asset. Data centers in Riyadh, AI startups in Dubai, and universities in Kuwait can all participate in a unified marketplace, governed by regional data sovereignty laws.

By open-sourcing this core brokerage engine, we invite the entire GCC developer community to join us in building this future.

---

## Core Features

### 1. The Universal Compute Broker (`/skills/compute-broker`)

The heart of the project. This is a production-ready, highly-commented agent skill that can be installed on any machine with an NVIDIA GPU.

- **Functionality:** It runs `nvidia-smi` to detect idle GPUs (utilization < 10%) and publishes their availability.
- **Standardized JSON Feed:** It outputs a clean, standardized JSON object following our proposed **Universal Compute Schema (UCS)**, making it easy to integrate with any marketplace or orchestration tool.

### 2. Sovereign Cloud Gateways (`/gateway`)

Plug-and-play modules for interacting with the GCC's leading sovereign cloud providers.

- **Core42 (UAE):** `core42_gateway.py` provides a template for programmatically provisioning GPU capacity from Core42's cloud, a key player in the UAE's sovereign AI ecosystem.
- **STC (Saudi Arabia):** `stc_sccc_gateway.py` demonstrates how to query and request Elastic Compute tiers from the Saudi Cloud Computing Company (SCCC), ensuring data residency and compliance within the Kingdom.

### 3. NCA & CST Compliance by Design

We have built this tool with Saudi Arabia's critical **National Cybersecurity Authority (NCA)** and **Communications, Space and Technology Commission (CST)** regulations in mind. The STC gateway and the sovereign inference skill are explicitly designed to operate within these compliance frameworks, making this a safe and legal tool for any agentic work running on STC infrastructure.

### 4. Financial Models for Context (`/models`)

To demonstrate the real-world utility of this infrastructure, we have included 12 de-identified, neutrally-branded AutoML scripts for the Islamic banking sector (e.g., `Regional_Islamic_Bank`). These showcase how a sovereign compute broker can power high-value, latency-sensitive tasks like fraud detection and risk modeling.

---

## Quick Start for Developers

1.  **Clone & Install:**
    ```bash
    git clone https://github.com/AgenThink/Sovereign-Alpha.git # Replace with actual repo URL
    cd Sovereign-Alpha
    pip install -r requirements.txt
    ```

2.  **Set API Keys:**
    Copy the `.env.example` file to `.env` and add your API keys for Core42 and STC.
    ```bash
    cp .env.example .env
    # Now edit .env with your keys
    ```

3.  **Run the Broker:**
    To start publishing your own idle compute, simply run the broker skill:
    ```bash
    python skills/compute-broker/broker.py
    ```

---

## How to Contribute

This is a community project. We invite all developers in the GCC to contribute.

- **Add New Gateways:** Help us expand the network by adding gateways for other regional clouds like Ooredoo, Zain, or Oracle's sovereign cloud instances.
- **Improve the Schema:** Contribute to the Universal Compute Schema to cover more resource types and metadata.
- **Build on Top:** Use this broker to build your own applications, marketplaces, and agentic systems.

See our [CONTRIBUTING.md](CONTRIBUTING.md) file for more details.

## License

Project Sovereign Alpha is licensed under the **Apache 2.0 License**, making it completely free for both private and commercial use. Our goal is to empower the region, not to restrict it.
