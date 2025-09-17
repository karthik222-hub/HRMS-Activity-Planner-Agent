#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import uvicorn
from src.api.app import app

if __name__ == "__main__":
    import socket
    
    # Find available port
    port = 8000
    while True:
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('localhost', port))
                break
        except OSError:
            port += 1
            if port > 8010:
                port = 8000
                break
    
    print(f"Starting Activity Planner Agent API...")
    print(f"API will be available at: http://localhost:{port}")
    print(f"API Documentation: http://localhost:{port}/docs")
    print(f"Health Check: http://localhost:{port}/health")
    print("\nPress Ctrl+C to stop the server")
    
    uvicorn.run(app, host="127.0.0.1", port=port)