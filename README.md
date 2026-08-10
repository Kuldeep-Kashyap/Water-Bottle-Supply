# Water-Bottle-Supply

## Overview

This repository contains the backend for a hyper-local water bottle delivery application. 
The backend is built with FastAPI and is designed to register users, authenticate them with JWT, accept water order requests, and manage order status. 
It utilizes spatial queries via GeoAlchemy2 to automatically select the nearest active water plant (micro-hub) based on customer GPS coordinates and enforces logistical constraints like payload capacity and minimum order quantities.

## What is implemented

- FastAPI backend service structured with strict separation of concerns (Routers, Services, Models, Schemas).
- User registration and login using phone number and password.
- JWT-based authentication for protected endpoints.
- Micro-hub (Water Plant) creation and management with spatial geometry (PostGIS).
- Customer order placement with delivery address, GPS location, Minimum Order Quantity (MOQ), and daily slot capacity validation.
- Automated routing to the nearest active micro-hub within a strict 3 KM delivery radius.
- User order retrieval for logged-in customers.
- Admin-only order status updates.
- PostgreSQL/PostGIS-compatible ORM setup with SQLAlchemy.
- Docker Compose setup for building a production-ready application and database simultaneously.

## Key endpoints

### Health & Auth
- `GET /health`
  - Simple health check returning service status.
- `POST /api/v1/auth/signup`
  - Register a new user (Request body: `name`, `phone_number`, `password`, `role`).
- `POST /api/v1/auth/login`
  - Authenticate a user and receive a JWT bearer token.

### Plants (Micro-Hubs)
- `POST /api/v1/plants/`
  - Create a new active water plant/micro-hub.
  - Request body: `name`, `address`, `latitude`, `longitude`, `is_active`.
- `GET /api/v1/plants/`
  - List all active water plants.

### Orders
- `POST /api/v1/orders`
  - Place a new water order.
  - Requires `Authorization: Bearer <token>` header.
  - Request body: `cans_count`, `delivery_address`, `latitude`, `longitude`.
  - *Business Logic:* Enforces a 3 KM delivery radius, checks MOQ (e.g., minimum 2 cans), and validates daily vehicle payload capacity before accepting the order.
- `GET /api/v1/orders`
  - Retrieve orders for the authenticated user.
- `PATCH /api/v1/orders/{order_id}/status`
  - Update an order status (Requires admin token).

## Notes on current code state

- The app is configured to use a PostGIS-enabled PostgreSQL database via `DATABASE_URL`.
- The startup path automatically creates all database tables (including spatial columns) using SQLAlchemy metadata.
- The `payments` API file exists to establish the folder structure but contains no implemented routes at this time (intended for future COD/WhatsApp integration).

## Docker Build and Run

To resolve local networking and database dependencies, this project uses Docker Compose to simultaneously spin up a PostGIS database and the FastAPI backend.

From the repository root, run the following command:

```bash
docker-compose up --build