# ⚙️ systemd Service Manager (Auto-Start + Resilient Services)

## 📌 Overview

This project focuses on **systemd** as a native Linux service manager to run and maintain an application as a background service.

The core idea:

* Run your app as a **managed system service**
* Ensure **auto-start on boot**
* Enable **automatic recovery on failure**

> Docker is used here only as a supporting tool to package the app. The main goal of this repository is to demonstrate **systemd-based service management**.

---

## 🧠 Why systemd Matters

In real systems, you don’t run apps manually using terminal commands. You need:

* Persistent services
* Controlled startup order
* Crash recovery
* Centralized logging

That’s exactly what **systemd** provides.

### Key Benefits

* ✅ Auto-start services on boot
* ✅ Restart failed services automatically
* ✅ Manage dependencies (e.g., wait for Docker)
* ✅ Centralized logs via `journalctl`
* ✅ Standardized service control interface

---

## 🏭 Where It’s Used in Industry

systemd is widely used in:

### 1. Backend Infrastructure

* API servers (FastAPI, Flask, Node.js)
* Internal tools and services

### 2. DevOps & Deployment

* Managing production services on Linux servers
* Automating service lifecycle

### 3. Microservices Environments

* Running multiple services reliably
* Ensuring restart policies

### 4. Edge & Embedded Systems

* Raspberry Pi / IoT devices
* Always-on services (data collection, monitoring)

### 5. Enterprise Systems

* Daemons
* Background workers
* Scheduled jobs

---

## 📁 Project Structure

```
SystemD_service_monitor/
│── app/
│   ├── main.py
│   ├── index.html
│   ├── style.css
│
│── Dockerfile
│── docker-compose.yml
│── requirements.txt
│
│── systemd/
│   └── service-monitor.service
```

---

## ⚙️ systemd Service Configuration

### Example Service File

```
[Unit]
Description=Service Monitor App
After=docker.service
Requires=docker.service

[Service]
User=syed-usman-ali
WorkingDirectory=/home/syed-usman-ali/Desktop/SystemD_service_monitor
ExecStart=/usr/bin/docker compose up -d
ExecStop=/usr/bin/docker compose down
Restart=always
TimeoutStartSec=0

[Install]
WantedBy=multi-user.target
```

---

## 🔧 What You Can Configure in systemd

### 1. Restart Policies

* `Restart=always`
* `Restart=on-failure`
* `Restart=no`

### 2. Dependency Management

* Start after specific services:

  * `After=docker.service`
  * `Requires=docker.service`

### 3. Working Directory

* Define exact execution path

### 4. User Context

* Run service as specific user:

  ```
  User=your-username
  ```

### 5. Logging

* View logs:

  ```bash
  journalctl -u service-monitor.service
  ```

### 6. Startup Behavior

* Enable at boot:

  ```bash
  sudo systemctl enable service-monitor.service
  ```

### 7. Service Control

```bash
sudo systemctl start service-monitor.service
sudo systemctl stop service-monitor.service
sudo systemctl restart service-monitor.service
```

---

## ▶️ Running the Project

### Manual Run (for testing)

```bash
docker compose up --build
```

---

## ⚡ Setup systemd Service

### 1. Copy service file

```bash
sudo cp systemd/service-monitor.service /etc/systemd/system/
```

### 2. Reload systemd

```bash
sudo systemctl daemon-reload
```

### 3. Enable service

```bash
sudo systemctl enable service-monitor.service
```

### 4. Start service

```bash
sudo systemctl start service-monitor.service
```

### 5. Check status

```bash
systemctl status service-monitor.service
```

---

## 🔁 Auto Start on Boot

After enabling, the service will:

* Start automatically when system boots
* Restart automatically if it crashes

---

## 🧪 Testing

After reboot:

```bash
systemctl status service-monitor.service
```

Then verify app:

```
http://localhost:8000
```

---

## ⚠️ Common Issues

### ❌ WorkingDirectory error

* Ensure absolute and correct path

### ❌ Service fails immediately

* Check logs:

  ```bash
  journalctl -xeu service-monitor.service
  ```

### ❌ Dependency issues

* Ensure required services (like Docker) are running

---

## 🔮 Future Improvements

* Replace Docker with direct binary execution (pure systemd demo)
* Add multiple services (microservice simulation)
* Add service health checks
* Integrate monitoring tools
* Add CI/CD deployment workflow

---

## 🎯 Conclusion

This project demonstrates how to:

✔ Use **systemd as a service manager**
✔ Run applications as background services
✔ Enable automatic startup and recovery
✔ Build a production-like service setup

It reflects a **real-world Linux service management pattern** used across servers and infrastructure.

---

## 👨‍💻 Author

Syed Usman Ali

---

## 📜 License

Open-source for learning and development purposes.
