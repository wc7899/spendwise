
#!/bin/bash

# Navigate to the SpendWise project folder
cd "$(dirname "$0")"

# Activate the virtual environment
source .venv/bin/activate

# Start the FastAPI backend
uvicorn backend.main:app --reload &
SERVER_PID=$!

# Wait for the server to start
sleep 3

# Open the SpendWise dashboard
open frontend/index.html

# Keep the terminal open while the server runs
wait $SERVER_PID
