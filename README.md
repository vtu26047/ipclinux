<<<<<<< HEAD
# liuxproject
=======
# Distributed Arithmetic Processing Service

A highly responsive, distributed arithmetic computation platform using Message Queue-based Inter-Process Communication (IPC).

## Architecture
- **Clients (FastAPI Web Server)**: Serve as submission nodes dynamically routing REST JSON requests into ZeroMQ requests.
- **Broker (ZeroMQ)**: A standalone ROUTER/DEALER node dispatching tasks across asynchronous nodes.
- **Workers (Python Processing Nodes)**: Scaled computationally bound applications processing mathematical queries securely (handling anomalies smoothly) and feeding logs heavily into a high-concurrency database.
- **Dashboard (Vanilla JS/CSS)**: An aesthetically beautiful glassmorphism dark-mode UI dynamically charting calculations per minute.

## System Schematic (Mermaid UML)

```mermaid
graph TD
    UI[Frontend Dashboard HTML/JS] -- POST / REST --> API[FastAPI Client Node]
    API -- zmq.REQ --> Broker[ZeroMQ ROUTER/DEALER Broker :5555]
    Broker -- zmq.DEALER --> Work1[Worker Node 1 :5556]
    Broker -- zmq.DEALER --> Work2[Worker Node 2 :5556]
    Broker -- zmq.DEALER --> Work3[Worker Node 3 :5556]
    
    Work1 -- Writes --> DB[(SQLite Database)]
    Work2 -- Writes --> DB
    Work3 -- Writes --> DB
    API -- Reads --> DB
    
    UI -- GET polling --> API
```

## Setup Instructions

1. Ensure you have Python installed.
2. The `venv` with `fastapi`, `uvicorn`, and `pyzmq` is created.
3. Run `python run_system.py` from the root directory to instantly launch the Message Broker, 3 computational Worker nodes, and the API web service.
4. Navigate your internet browser to `http://127.0.0.1:8000` to interact with the system.

## Folder Structure

```
├── run_system.py          # Unified entry point orchestrator orchestrating IPC instances
├── README.md              # Project Manual
├── backend/
│   ├── database.py        # Centralized configurations & persistence
│   ├── queue_broker.py    # Standalone Broker Process
│   ├── worker.py          # Computation Node Logic
│   └── client_api.py      # Exposed UI wrapper for dispatching logic to IPC Queues
└── frontend/
    ├── index.html         # Rich interface markup
    ├── styles.css         # Modern glassmorphism dark theme
    └── app.js             # Data-fetching loop polling logic
```
>>>>>>> 6cbb59b (Initial commit of Distributed Arithmetic Processing Service)
