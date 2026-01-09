# 🚨 Site-Watch: Stateful Microservice Monitor

**Site-Watch** is a containerized monitoring tool built with Python. It provides real-time health checks for web services and uses a state-aware alerting system to notify engineers via Discord only when a status change occurs, preventing "alert fatigue".

## 🌟 Key Features

* **Stateful Alerting**: Logic that tracks "Down" and "Recovery" states to send only one notification per event.
* **Microservice Readiness**: Designed to run in Docker with internal service discovery.
* **Security First**: Zero hardcoded secrets; utilizes environment variable injection and `.env` support.
* **DevOps Optimized**: Multi-stage style Dockerfile with layer caching for rapid deployment.

## 🏗 Project Architecture

The project utilizes a **Microservice Architecture** where two isolated containers communicate over a private Docker bridge network.

1. **Target Service**: A lightweight Python `http.server` representing the application to be monitored.
2. **Monitor Service**: The Python logic performing health checks and state management.

## 🚀 Getting Started

### Prerequisites

* **Docker & Docker Compose**: Must be installed on your local machine.
* **Discord Server & Webhook URL**:
> **Note:** To receive alerts, you must have access to a Discord server where you can create a Webhook. The process of setting up a Discord server and managing Webhook permissions is **outside the scope of this project**. Please refer to the [Official Discord Webhook Guide](https://support.discord.com/hc/en-us/articles/228383668-Intro-to-Webhooks) to obtain your URL.



### Installation & Setup

1. **Clone the repository**:
```bash
git clone https://github.com/yourusername/site-watch.git
cd site-watch
```


2. **Configure Secrets**:
Create a `.env` file in the root directory and paste your Discord URL:
```text
WEBHOOK_URL=https://discord.com/api/webhooks/your_token_here
```


3. **Launch with Docker Compose**:
```bash
docker compose up --build
```



## 🧪 Testing the Alerts

To verify the stateful alerting logic, you can manually stop the target website:

```bash
# Stop the website (Triggers "Down" Alert)
docker compose stop my_website

# Start the website (Triggers "Recovery" Alert)
docker compose start my_website
```

## 🛠 Tech Stack

* **Language**: Python 3 (Requests, Discord-Webhook).
* **Containerization**: Docker, Docker Compose.
* **Quality Assurance**: Pylint (PEP 8 Compliance).
---