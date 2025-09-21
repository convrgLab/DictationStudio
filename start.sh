#!/bin/bash

# Dictation Studio Startup Script
echo "🚀 Starting Dictation Studio..."

# Set environment variables
export API_KEY=test-api-key

# Activate virtual environment
source .venv/bin/activate

# Start backend API
echo "📡 Starting API server..."
python -m uvicorn apps.api.main:app --host 127.0.0.1 --port 8000 &
API_PID=$!

# Wait a moment for API to start
sleep 3

# Start frontend
echo "🎨 Starting frontend..."
cd apps/web
npm run dev &
FRONTEND_PID=$!

# Wait a moment for frontend to start
sleep 3

echo ""
echo "✅ Dictation Studio is now running!"
echo ""
echo "🌐 Frontend: http://localhost:3000"
echo "🔧 API: http://127.0.0.1:8000"
echo "📚 API Docs: http://127.0.0.1:8000/docs"
echo ""
echo "Press Ctrl+C to stop both services"

# Function to cleanup on exit
cleanup() {
    echo ""
    echo "🛑 Stopping Dictation Studio..."
    kill $API_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ Stopped!"
    exit 0
}

# Set trap to cleanup on script exit
trap cleanup SIGINT SIGTERM

# Wait for user to stop
wait
