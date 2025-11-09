#!/usr/bin/env python3
"""
Simple Web Server for Web3 Smart Contract Dashboard
Serves the HTML dashboard locally
"""
import http.server
import socketserver
import webbrowser
import os
from pathlib import Path

def start_web_server(port=8000):
    """Start a simple web server to serve the dashboard"""
    
    # Change to the project directory
    project_dir = Path(__file__).parent
    os.chdir(project_dir)
    
    # Check if dashboard file exists
    dashboard_file = project_dir / "web_dashboard.html"
    if not dashboard_file.exists():
        print("❌ Dashboard file not found!")
        return False
    
    # Create HTTP server
    handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", port), handler) as httpd:
            print(f"🌐 Web3 Smart Contract Dashboard")
            print(f"📡 Server running at: http://localhost:{port}")
            print(f"🔗 Dashboard URL: http://localhost:{port}/web_dashboard.html")
            print(f"📁 Serving files from: {project_dir}")
            print("\n" + "="*50)
            print("📋 How to use:")
            print("1. Open your browser and go to the dashboard URL")
            print("2. Connect your MetaMask wallet")
            print("3. Enter your contract addresses")
            print("4. Start interacting with your contracts!")
            print("="*50)
            print("\nPress Ctrl+C to stop the server")
            
            # Try to open browser automatically
            try:
                webbrowser.open(f"http://localhost:{port}/web_dashboard.html")
                print("🚀 Browser opened automatically!")
            except:
                print("⚠️  Could not open browser automatically")
            
            # Start serving
            httpd.serve_forever()
            
    except OSError as e:
        if e.errno == 10048:  # Port already in use
            print(f"❌ Port {port} is already in use. Try a different port:")
            print(f"   python web_server.py --port {port + 1}")
        else:
            print(f"❌ Error starting server: {e}")
        return False
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
        return True

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Start Web3 Smart Contract Dashboard Server')
    parser.add_argument('--port', type=int, default=8000, help='Port to run server on')
    parser.add_argument('--no-browser', action='store_true', help='Do not open browser automatically')
    
    args = parser.parse_args()
    
    print("🚀 Starting Web3 Smart Contract Dashboard Server...")
    start_web_server(args.port)

if __name__ == "__main__":
    main()




