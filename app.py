import http.server
import socketserver
import webbrowser
import socket

# This function automatically finds ANY open port on your computer
def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('127.0.0.1', 0)) # 0 tells Windows to pick any random free port
        return s.getsockname()[1]

def run_server():
    PORT = find_free_port()
    # Using 127.0.0.1 (localhost) bypasses most Windows firewall restrictions
    HANDLER = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("127.0.0.1", PORT), HANDLER) as httpd:
            print(f"\n[SUCCESS] Kerala Tourism website is live!")
            print(f"[LINK] Click here to open: http://127.0.0.1:{PORT}")
            print("Press CTRL + C in the terminal to stop the server.\n")
            
            # Automatically open the browser
            webbrowser.open(f"http://127.0.0.1:{PORT}")
            
            # Start the server
            httpd.serve_forever()
    except Exception as e:
        print(f"Error starting server: {e}")

if __name__ == "__main__":
    run_server()
