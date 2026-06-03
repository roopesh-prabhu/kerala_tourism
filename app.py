import http.server
import socketserver
import webbrowser
import socket
import json
import sqlite3
import os
from urllib.parse import parse_qs
from pathlib import Path

DB_FILENAME = "customer_data.sqlite3"


class BookingRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom request handler that serves static files and handles form submissions."""
    
    def do_GET(self):
        """Handle GET requests for viewing bookings."""
        if self.path == '/view-bookings':
            self.send_bookings_page()
        else:
            super().do_GET()
    
    def send_bookings_page(self):
        """Generate and send the bookings view page as HTML."""
        try:
            db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_FILENAME)
            connection = sqlite3.connect(db_path)
            connection.row_factory = sqlite3.Row
            cursor = connection.cursor()
            
            cursor.execute(
                "SELECT id, full_name, phone, email, destination, trip_duration, start_date, end_date, guide_required FROM booking_requests ORDER BY id DESC"
            )
            rows = cursor.fetchall()
            connection.close()
            
            # Generate HTML table
            table_rows = ""
            if rows:
                for row in rows:
                    table_rows += f"""
                    <tr>
                        <td>{row['id']}</td>
                        <td>{row['full_name']}</td>
                        <td>{row['phone']}</td>
                        <td>{row['email']}</td>
                        <td>{row['destination']}</td>
                        <td>{row['trip_duration']}</td>
                        <td>{row['start_date']}</td>
                        <td>{row['end_date']}</td>
                        <td>{row['guide_required']}</td>
                    </tr>
                    """
                status_message = f"<p style='color: green;'><strong>Total Bookings: {len(rows)}</strong></p>"
            else:
                table_rows = "<tr><td colspan='9' style='text-align: center; padding: 20px;'>No booking requests found.</td></tr>"
                status_message = "<p style='color: orange;'><strong>No bookings yet.</strong></p>"
            
            html_content = f"""
            <!DOCTYPE html>
            <html lang="en">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Booking Requests - Kerala Tourism</title>
                <style>
                    * {{
                        margin: 0;
                        padding: 0;
                        box-sizing: border-box;
                    }}
                    body {{
                        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
                        background-color: #f5f5f5;
                        padding: 20px;
                    }}
                    .container {{
                        max-width: 1200px;
                        margin: 0 auto;
                        background: white;
                        border-radius: 8px;
                        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
                        padding: 40px;
                    }}
                    h1 {{
                        color: #333;
                        margin-bottom: 10px;
                        text-align: center;
                    }}
                    .header {{
                        text-align: center;
                        margin-bottom: 30px;
                    }}
                    .header p {{
                        color: #666;
                        margin: 10px 0;
                    }}
                    table {{
                        width: 100%;
                        border-collapse: collapse;
                        margin-top: 20px;
                    }}
                    th {{
                        background-color: #2c5282;
                        color: white;
                        padding: 15px;
                        text-align: left;
                        font-weight: 600;
                        border-bottom: 2px solid #1e3a5f;
                    }}
                    td {{
                        padding: 12px 15px;
                        border-bottom: 1px solid #ddd;
                        color: #333;
                    }}
                    tr:hover {{
                        background-color: #f9f9f9;
                    }}
                    tr:last-child td {{
                        border-bottom: none;
                    }}
                    .back-button {{
                        display: inline-block;
                        margin-bottom: 20px;
                        padding: 10px 20px;
                        background-color: #2c5282;
                        color: white;
                        text-decoration: none;
                        border-radius: 5px;
                        font-weight: 500;
                        transition: background-color 0.3s;
                    }}
                    .back-button:hover {{
                        background-color: #1e3a5f;
                    }}
                    .no-data {{
                        text-align: center;
                        color: #999;
                        padding: 40px;
                        font-size: 16px;
                    }}
                </style>
            </head>
            <body>
                <div class="container">
                    <a href="/" class="back-button">← Back to Home</a>
                    
                    <div class="header">
                        <h1>Travel Booking Requests</h1>
                        <p>All customer bookings from the Kerala Tourism website</p>
                        {status_message}
                    </div>
                    
                    <table>
                        <thead>
                            <tr>
                                <th>ID</th>
                                <th>Full Name</th>
                                <th>Phone</th>
                                <th>Email</th>
                                <th>Destination</th>
                                <th>Duration (Days)</th>
                                <th>Start Date</th>
                                <th>End Date</th>
                                <th>Guide Required</th>
                            </tr>
                        </thead>
                        <tbody>
                            {table_rows}
                        </tbody>
                    </table>
                </div>
            </body>
            </html>
            """
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))
            
            print(f"[INFO] Viewed bookings page. Total records: {len(rows)}")
            
        except sqlite3.Error as e:
            print(f"[ERROR] Database error while fetching bookings: {e}")
            self.send_error(500, "Database error while fetching bookings")
        except Exception as e:
            print(f"[ERROR] Unexpected error: {e}")
            self.send_error(500, "Server error")
    
    def do_POST(self):
        """Handle POST requests for booking form submissions."""
        if self.path == '/submit_booking':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_length).decode('utf-8')
                booking_data = json.loads(body)
                
                # Validate required fields
                required_fields = ['fullName', 'phone', 'email', 'destination', 'durationDays', 'startDate', 'endDate', 'guideRequired']
                for field in required_fields:
                    if field not in booking_data or not booking_data[field]:
                        self.send_error_response(400, f"Missing required field: {field}")
                        return
                
                # Connect to SQLite database
                db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_FILENAME)
                connection = sqlite3.connect(db_path)
                cursor = connection.cursor()
                
                # Extract data from booking form
                full_name = booking_data.get('fullName', '').strip()
                phone = booking_data.get('phone', '').strip()
                email = booking_data.get('email', '').strip()
                destination = booking_data.get('destination', '').strip()
                trip_duration = int(booking_data.get('durationDays', 0))
                start_date = booking_data.get('startDate', '').strip()
                end_date = booking_data.get('endDate', '').strip()
                guide_required = booking_data.get('guideRequired', 'no').strip()
                
                # Insert into booking_requests table
                cursor.execute(
                    """
                    INSERT INTO booking_requests 
                    (full_name, phone, email, destination, trip_duration, start_date, end_date, guide_required) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (full_name, phone, email, destination, trip_duration, start_date, end_date, guide_required)
                )
                
                connection.commit()
                booking_id = cursor.lastrowid
                connection.close()
                
                print(f"[DATABASE] Booking submitted successfully! ID: {booking_id}")
                print(f"  Name: {full_name}")
                print(f"  Email: {email}")
                print(f"  Destination: {destination}")
                print(f"  Duration: {trip_duration} days")
                print(f"  Guide Required: {guide_required}")
                print()
                
                self.send_success_response(200, {'message': 'Booking saved successfully!', 'bookingId': booking_id})
                
            except json.JSONDecodeError:
                self.send_error_response(400, "Invalid JSON data")
            except sqlite3.Error as e:
                print(f"[ERROR] Database error: {e}")
                self.send_error_response(500, f"Database error: {str(e)}")
            except Exception as e:
                print(f"[ERROR] Unexpected error: {e}")
                self.send_error_response(500, f"Server error: {str(e)}")
        else:
            self.send_error_response(404, "Not Found")
    
    def send_success_response(self, status_code, data):
        """Send a JSON success response."""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        response = json.dumps(data).encode('utf-8')
        self.wfile.write(response)
    
    def send_error_response(self, status_code, message):
        """Send a JSON error response."""
        self.send_response(status_code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        response = json.dumps({'error': message}).encode('utf-8')
        self.wfile.write(response)
    
    def do_OPTIONS(self):
        """Handle CORS preflight requests."""
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()


# This function automatically finds ANY open port on your computer
def find_free_port():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(('127.0.0.1', 0)) # 0 tells Windows to pick any random free port
        return s.getsockname()[1]


def run_server():
    PORT = find_free_port()
    # Using 127.0.0.1 (localhost) bypasses most Windows firewall restrictions
    HANDLER = BookingRequestHandler
    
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
