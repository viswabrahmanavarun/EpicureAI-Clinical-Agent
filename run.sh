#!/bin/bash

# Start the backend API in the background
echo "Starting FastAPI backend..."
cd /Users/varun/Desktop/Mediacal_Agent
source venv/bin/activate
uvicorn main:app --reload &
BACKEND_PID=$!

# Wait for backend to start
sleep 3

# Start a simple HTTP server for the frontend
echo "Starting frontend server..."
cd /Users/varun/Desktop/Mediacal_Agent/frontend
python3 -m http.server 3000 &
FRONTEND_PID=$!

echo "✅ Backend running on http://127.0.0.1:8000"
echo "✅ Frontend running on http://127.0.0.1:3000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Keep script running
wait
