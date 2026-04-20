#!/bin/bash

# Start ngrok in the background
ngrok http 20000 > /tmp/ngrok.log 2>&1 &
NGROK_PID=$!

echo "ngrok started (PID: $NGROK_PID)"

echo "Running requestor/replier apps..."

# Run the main application
uv run main.py
