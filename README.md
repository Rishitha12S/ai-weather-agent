# 🌤️ AI Weather Agent using MCP

## 📌 Overview
This project implements an AI agent that uses the Model Context Protocol (MCP) to retrieve weather data from an external tool and generate intelligent responses.

---

## 🎯 Objective
To demonstrate how an AI agent can interact with external data sources using MCP and produce meaningful outputs.

---

## ⚙️ Technologies Used
- Python
- FastAPI
- MCP Concept (Tool Integration)

---

## 🧠 How It Works
1. User provides a city name
2. Agent calls MCP tool (`mcp_tool.py`)
3. Tool returns structured weather data
4. Agent processes data and generates response

---

## 🚀 How to Run

```bash
uvicorn main:app --reload
