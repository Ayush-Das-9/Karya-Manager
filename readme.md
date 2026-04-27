# ⚡ gestionnaire de tâches

A full-stack CRUD (Create, Read, Update, Delete) application demonstrating NoSQL database integration. This project features a high-performance **FastAPI** backend connected to a **MongoDB Atlas** cloud cluster, paired with an immersive, custom-styled vanilla JavaScript frontend.

## ✨ Features

* **🚀 Complete CRUD Operations:** Create new tasks, read the task list, toggle task status (Update), and purge tasks (Delete).
* **⚡ Modern Backend:** Built with FastAPI for rapid execution and Pydantic for strict data validation.
* **🍃 Cloud NoSQL Database:** Fully integrated with MongoDB Atlas for flexible document storage.
* **🎨 Immersive UI:** A "Quantum Core" themed frontend with custom CSS animations, hover states, and dynamic data cards.
* **🟢 Live Status Indicator:** Real-time polling to verify the connection between the frontend, backend, and database.

---

## 🛠️ Tech Stack

* **Backend:** Python 3.x, FastAPI, Uvicorn, PyMongo
* **Database:** MongoDB Atlas (M0 Free Cluster)
* **Frontend:** HTML5, CSS3, Vanilla JavaScript (Fetch API)

---

## 📋 Prerequisites

Before running this project, ensure you have the following installed:
* [Python 3.7+](https://www.python.org/downloads/)
* A free [MongoDB Atlas](https://www.mongodb.com/cloud/atlas/register) account

---

## 🚀 Setup & Installation

### 1. Configure MongoDB Atlas
1. Create a Free Cluster (M0) in MongoDB Atlas.
2. Go to **Database Access** and create a user with a password.
3. Go to **Network Access** and add `0.0.0.0/0` to allow connections from anywhere (or whitelist your specific IP).
4. Click **Connect** -> **Connect your application** (Python driver) and copy your Connection String.

### 2. Set Up the Backend Environment
Open your terminal and install the required Python dependencies:

```bash
pip install fastapi uvicorn pymongo pydantic