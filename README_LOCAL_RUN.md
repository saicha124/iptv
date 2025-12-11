# How to Run MAC☆ScAn Pro Interface Locally

This project is a high-fidelity **React/TypeScript** frontend interface designed to visualize the operations of the `MAC☆ScAn` Python tool. 

## 🚀 Quick Start

1.  **Install Node.js**: Ensure you have Node.js installed on your laptop.
2.  **Download Code**: Download this project folder.
3.  **Install Dependencies**:
    ```bash
    npm install
    ```
4.  **Run the Interface**:
    ```bash
    npm run dev
    ```
5.  **Open Browser**: Navigate to `http://localhost:5000` to see the interface.

## ⚠️ Important Note

This interface is currently running in **Simulation Mode**. 
- It **does not** execute the actual Python script.
- It **does not** perform real network attacks.
- It **simulates** the behavior of the scanner for design and prototyping purposes.

## 🔗 Connecting to Real Python Logic

To make this interface functional with your Python script, you would need to:

1.  Create a **Python Backend** (using Flask or FastAPI).
2.  Expose endpoints (e.g., `POST /api/scan`).
3.  Modify your `MAC☆ScAn.py` script to return JSON data instead of printing to the console.
4.  Update the React frontend (`client/src/pages/scanner.tsx`) to fetch from your local Python API instead of using `setInterval` simulations.
