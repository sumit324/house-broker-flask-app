# 🏠 Flask House Broker Application (3-Tier + Docker)

A **complete 3-tier web application** built using **Flask (Python)**, **MySQL**, and **Docker**.  
This project allows users to **add and view property listings** with a clean architecture and containerized setup.

---

# 📌 Table of Contents

- Project Overview
- Features
- Tech Stack
- Architecture
- Project Structure
- Prerequisites
- Step-by-Step Setup
- Running the Application
- Usage Guide
- Troubleshooting
- Future Improvements
- Resume Use

---

# 🚀 Project Overview

This is a **real estate / house broker system** where users can:

- Add new house listings  
- View available houses  
- Store data in MySQL database  

The application follows **3-tier architecture**:

---

# ✨ Features

- ➕ Add house/property  
- 📋 View all properties  
- 💾 MySQL database storage  
- 🐳 Dockerized environment  
- ⚡ Simple UI using Jinja templates  

---

# 🛠️ Tech Stack

- **Backend:** Flask (Python)
- **Frontend:** HTML, Jinja2
- **Database:** MySQL
- **ORM:** Flask-SQLAlchemy
- **DevOps:** Docker, Docker Compose

---



---

# 📁 Project Structure

house-broker-app/
│
├── app/
│ ├── init.py
│ ├── models.py
│ ├── routes.py
│ ├── config.py
│
├── templates/
│ ├── index.html
│ ├── add_house.html
│
├── static/
│
├── requirements.txt
├── run.py
├── Dockerfile
├── docker-compose.yml
└── .env

---

# ⚙️ Prerequisites

Make sure you have installed:

- Docker
- Docker Compose

Check installation:

```bash
docker --version
docker-compose --version

