# DTCC CTM Simulator

This is a simple simulator for the DTCC Central Trade Manager (CTM) platform. It allows users to submit trades and view their status.

## Setup and Usage

### Backend

1.  Navigate to the `backend` directory:
    ```bash
    cd backend
    ```
2.  Install the required Python packages:
    ```bash
    pip install -r requirements.txt
    ```
3.  Run the Flask application:
    ```bash
    python app.py
    ```
    The backend server will be running at `http://127.0.0.1:5000`.

### Frontend

1.  Open the `frontend/index.html` file in your web browser.
2.  Use the form to submit trades.
3.  The status of submitted trades will be displayed below the form.
