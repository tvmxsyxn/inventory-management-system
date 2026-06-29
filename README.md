# Inventory Management System

Manufacturing Practice Project — Baikal School of BRICS, IRNITU  
**Student:** Tumasyan Artem Yurikovich, AIb-24-1  
**Supervisor:** Nazih Errahel  
**Period:** 29.06.2026 – 25.07.2026

---

## Topic

Design and Implementation of an Inventory Management System for a Small Retail Business (SD-04).

## Problem

Small retail shops struggle to track stock levels, supplier contacts, and sales without a proper system. Spreadsheets get messy, items run out without warning, and there is no easy way to search or filter inventory.

## Planned Solution

A REST API built with Python and FastAPI that will allow a shop owner to manage products, suppliers, categories, and sales records through a clean interface with automatic low-stock alerts.

## Planned Tech Stack

- Python 3.12 + FastAPI
- PostgreSQL + SQLAlchemy
- Docker + Docker Compose
- pytest
- Swagger / OpenAPI

## Project Structure (planned)

```
inventory-app/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── routers/
├── tests/
├── scripts/
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Status

Week 1 — project setup, topic approved, repository created.  
Implementation in progress.
