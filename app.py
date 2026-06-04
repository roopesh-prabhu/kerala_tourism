import http.server
import socketserver
import webbrowser
import socket
import json
import sqlite3
import os
import uuid
from datetime import datetime, timedelta
from urllib.parse import parse_qs, urlparse
from pathlib import Path
from customer_db import initialize_database

DB_FILENAME = "customer_data.sqlite3"


class BookingRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom request handler that serves static files and handles form submissions."""
    
    def do_GET(self):
        """Handle GET requests for viewing bookings or receipts."""
        parsed_path = urlparse(self.path)
        path = parsed_path.path
        query_params = parse_qs(parsed_path.query)
        
        if path == '/view-bookings':
            self.send_bookings_page()
        elif path == '/receipt':
            transaction_id = query_params.get('txn', [None])[0]
            if transaction_id:
                self.send_receipt_page(transaction_id)
            else:
                self.send_error_response(400, "Missing transaction ID")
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
                "SELECT id, transaction_id, full_name, phone, email, destination, number_of_travelers, trip_duration, start_date, end_date, total_amount, guide_required FROM booking_requests ORDER BY id DESC"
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
                        <td>{row['transaction_id']}</td>
                        <td>{row['full_name']}</td>
                        <td>{row['phone']}</td>
                        <td>{row['email']}</td>
                        <td>{row['destination']}</td>
                        <td>{row['number_of_travelers']}</td>
                        <td>{row['trip_duration']}</td>
                        <td>{row['start_date']}</td>
                        <td>{row['end_date']}</td>
                        <td>₹{row['total_amount']:,}</td>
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
                                <th>Transaction ID</th>
                                <th>Full Name</th>
                                <th>Phone</th>
                                <th>Email</th>
                                <th>Destination</th>
                                <th>Travelers</th>
                                <th>Duration (Days)</th>
                                <th>Start Date</th>
                                <th>End Date</th>
                                <th>Total Amount</th>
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
    
    def send_receipt_page(self, transaction_id):
        """Generate and send a professional receipt page as HTML."""
        try:
            db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_FILENAME)
            connection = sqlite3.connect(db_path)
            connection.row_factory = sqlite3.Row
            cursor = connection.cursor()
            
            cursor.execute(
                "SELECT * FROM booking_requests WHERE transaction_id = ?",
                (transaction_id,)
            )
            booking = cursor.fetchone()
            connection.close()
            
            if not booking:
                self.send_error_response(404, "Receipt not found")
                return
            
            # Calculate booking details
            subtotal = booking['total_amount']
            tax = int(subtotal * 0.05)  # 5% GST
            total = subtotal + tax
            
            html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Kerala Tours - Booking Receipt</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .receipt-container {{
            max-width: 900px;
            margin: 0 auto;
            background: #ffffff;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
            overflow: hidden;
        }}
        
        .receipt-header {{
            background: linear-gradient(135deg, #1e4620 0%, #2a5a2a 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        
        .logo {{
            font-size: 2.5rem;
            font-weight: 800;
            margin-bottom: 10px;
            letter-spacing: -1px;
        }}
        
        .tagline {{
            font-size: 0.95rem;
            opacity: 0.9;
            letter-spacing: 1px;
            text-transform: uppercase;
        }}
        
        .status-badge {{
            display: inline-block;
            background: #1abc9c;
            color: white;
            padding: 10px 25px;
            border-radius: 50px;
            font-weight: 700;
            margin-top: 15px;
            font-size: 0.9rem;
            box-shadow: 0 4px 15px rgba(26, 188, 156, 0.3);
        }}
        
        .receipt-content {{
            padding: 40px;
        }}
        
        .section {{
            margin-bottom: 30px;
        }}
        
        .section-title {{
            font-size: 1.3rem;
            font-weight: 700;
            color: #1e4620;
            margin-bottom: 15px;
            padding-bottom: 10px;
            border-bottom: 2px solid #f4b251;
        }}
        
        .details-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
        }}
        
        @media (max-width: 600px) {{
            .details-grid {{
                grid-template-columns: 1fr;
            }}
        }}
        
        .detail-row {{
            display: flex;
            justify-content: space-between;
            padding: 12px 0;
            border-bottom: 1px solid #f0f0f0;
        }}
        
        .detail-row:last-child {{
            border-bottom: none;
        }}
        
        .detail-label {{
            color: #666;
            font-weight: 600;
        }}
        
        .detail-value {{
            color: #1e4620;
            font-weight: 700;
        }}
        
        .pricing-table {{
            margin-top: 20px;
            border-top: 2px solid #f4b251;
            padding-top: 20px;
        }}
        
        .pricing-row {{
            display: flex;
            justify-content: space-between;
            padding: 12px 0;
            font-size: 1rem;
        }}
        
        .pricing-label {{
            color: #666;
        }}
        
        .pricing-value {{
            font-weight: 600;
            color: #1e4620;
        }}
        
        .pricing-total {{
            background: linear-gradient(135deg, #1e4620 0%, #2a5a2a 100%);
            color: white;
            padding: 15px;
            border-radius: 10px;
            display: flex;
            justify-content: space-between;
            font-size: 1.3rem;
            font-weight: 700;
            margin-top: 20px;
        }}
        
        .travelers-section {{
            margin-top: 30px;
        }}
        
        .traveler-card {{
            background: #f9f9f9;
            border-left: 4px solid #f4b251;
            padding: 15px;
            margin-bottom: 10px;
            border-radius: 5px;
        }}
        
        .traveler-card strong {{
            color: #1e4620;
        }}
        
        .action-buttons {{
            display: flex;
            gap: 10px;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 2px solid #f0f0f0;
        }}
        
        .btn {{
            padding: 12px 30px;
            border: none;
            border-radius: 10px;
            font-weight: 600;
            cursor: pointer;
            font-size: 1rem;
            transition: all 0.3s ease;
        }}
        
        .btn-pdf {{
            background: linear-gradient(135deg, #f4b251 0%, #e89f33 100%);
            color: white;
            box-shadow: 0 4px 15px rgba(244, 178, 81, 0.3);
        }}
        
        .btn-pdf:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(244, 178, 81, 0.4);
        }}
        
        .btn-home {{
            background: #1e4620;
            color: white;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            box-shadow: 0 4px 15px rgba(30, 70, 32, 0.2);
        }}
        
        .btn-home:hover {{
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(30, 70, 32, 0.3);
        }}
        
        .receipt-footer {{
            text-align: center;
            padding: 20px;
            background: #f9f9f9;
            color: #999;
            font-size: 0.9rem;
        }}
        
        .divider {{
            height: 2px;
            background: linear-gradient(to right, transparent, #f4b251, transparent);
            margin: 30px 0;
        }}
        
        .confirmation-mark {{
            display: inline-block;
            width: 50px;
            height: 50px;
            background: #1abc9c;
            color: white;
            border-radius: 50%;
            line-height: 50px;
            text-align: center;
            font-size: 2rem;
            margin: 20px 0;
        }}
        
        @media print {{
            body {{
                background: white;
                padding: 0;
            }}
            .receipt-container {{
                box-shadow: none;
                border-radius: 0;
                max-width: 100%;
            }}
            .action-buttons {{
                display: none;
            }}
        }}
        
        @media (max-width: 600px) {{
            .receipt-header {{
                padding: 30px 20px;
            }}
            .logo {{
                font-size: 2rem;
            }}
            .receipt-content {{
                padding: 20px;
            }}
            .details-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <div class="receipt-container" id="receiptContent">
        <div class="receipt-header">
            <div class="logo">🌴 KERALA TOURS</div>
            <p class="tagline">Your Journey, Our Passion</p>
            <div class="status-badge">✓ BOOKING CONFIRMED</div>
        </div>
        
        <div class="receipt-content">
            <div class="confirmation-mark">✓</div>
            
            <div class="section">
                <h2 class="section-title">Booking Confirmation</h2>
                <div class="details-grid">
                    <div>
                        <div class="detail-row">
                            <span class="detail-label">Transaction ID</span>
                            <span class="detail-value">{booking['transaction_id']}</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">Booking Date</span>
                            <span class="detail-value">{booking['booking_date']}</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">Status</span>
                            <span class="detail-value" style="color: #1abc9c;">CONFIRMED</span>
                        </div>
                    </div>
                    <div>
                        <div class="detail-row">
                            <span class="detail-label">Customer Name</span>
                            <span class="detail-value">{booking['full_name']}</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">Email</span>
                            <span class="detail-value">{booking['email']}</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">Phone</span>
                            <span class="detail-value">{booking['phone']}</span>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="divider"></div>
            
            <div class="section">
                <h2 class="section-title">Tour Details</h2>
                <div class="details-grid">
                    <div>
                        <div class="detail-row">
                            <span class="detail-label">Destination</span>
                            <span class="detail-value">{booking['destination']}</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">Duration</span>
                            <span class="detail-value">{booking['trip_duration']} Days</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">Travelers</span>
                            <span class="detail-value">{booking['number_of_travelers']}</span>
                        </div>
                    </div>
                    <div>
                        <div class="detail-row">
                            <span class="detail-label">Start Date</span>
                            <span class="detail-value">{booking['start_date']}</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">End Date</span>
                            <span class="detail-value">{booking['end_date']}</span>
                        </div>
                        <div class="detail-row">
                            <span class="detail-label">Guide Required</span>
                            <span class="detail-value">{'Yes' if booking['guide_required'] == 'yes' else 'No'}</span>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="divider"></div>
            
            <div class="section">
                <h2 class="section-title">Payment Summary</h2>
                <div class="pricing-table">
                    <div class="pricing-row">
                        <span class="pricing-label">Price per Person (per day)</span>
                        <span class="pricing-value">₹{booking['price_per_person']:,}</span>
                    </div>
                    <div class="pricing-row">
                        <span class="pricing-label">Number of Travelers</span>
                        <span class="pricing-value">{booking['number_of_travelers']}</span>
                    </div>
                    <div class="pricing-row">
                        <span class="pricing-label">Duration</span>
                        <span class="pricing-value">{booking['trip_duration']} days</span>
                    </div>
                    <div class="pricing-row">
                        <span class="pricing-label">Subtotal</span>
                        <span class="pricing-value">₹{subtotal:,}</span>
                    </div>
                    <div class="pricing-row">
                        <span class="pricing-label">GST (5%)</span>
                        <span class="pricing-value">₹{tax:,}</span>
                    </div>
                    <div class="pricing-total">
                        <span>TOTAL</span>
                        <span>₹{total:,}</span>
                    </div>
                </div>
            </div>
            
            <div class="action-buttons">
                <button class="btn btn-pdf" onclick="downloadPDF()">Bill</button>
                <a href="/" class="btn btn-home">← Back to Home</a>
            </div>
        </div>
        
        <div class="receipt-footer">
            <p>Thank you for booking with Kerala Tours! We look forward to providing you an unforgettable experience.</p>
            <p style="margin-top: 10px;">For support, contact us at: support@keralatours.com | +91 90728 04770</p>
        </div>
    </div>
    
    <script>
        function downloadPDF() {{
            const element = document.getElementById('receiptContent');
            const opt = {{
                margin: 10,
                filename: 'Kerala-Tours-Receipt-{transaction_id}.pdf',
                image: {{ type: 'jpeg', quality: 0.98 }},
                html2canvas: {{ scale: 2 }},
                jsPDF: {{ orientation: 'portrait', unit: 'mm', format: 'a4' }}
            }};
            html2pdf().set(opt).from(element).save();
        }}
    </script>
</body>
</html>
            """
            
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content.encode('utf-8'))
            
            print(f"[INFO] Receipt viewed for transaction ID: {transaction_id}")
            
        except sqlite3.Error as e:
            print(f"[ERROR] Database error while fetching receipt: {e}")
            self.send_error_response(500, "Database error while fetching receipt")
        except Exception as e:
            print(f"[ERROR] Unexpected error while generating receipt: {e}")
            self.send_error_response(500, "Server error while generating receipt")
    
    def do_POST(self):
        """Handle POST requests for booking form submissions."""
        if self.path == '/submit_booking':
            try:
                content_length = int(self.headers.get('Content-Length', 0))
                body = self.rfile.read(content_length).decode('utf-8')
                booking_data = json.loads(body)
                
                # Validate required fields (endDate is not required; duration is selected)
                required_fields = ['fullName', 'phone', 'email', 'destination', 'numberOfTravelers', 'durationDays', 'startDate', 'pricePerPerson', 'totalAmount']
                for field in required_fields:
                    if field not in booking_data or booking_data[field] is None:
                        self.send_error_response(400, f"Missing required field: {field}")
                        return
                
                # Connect to SQLite database
                db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_FILENAME)
                connection = sqlite3.connect(db_path)
                cursor = connection.cursor()
                
                # Generate transaction ID
                timestamp = datetime.now().strftime("%Y%m%d")
                unique_suffix = str(uuid.uuid4())[:8].upper()
                transaction_id = f"TXN-{timestamp}-{unique_suffix}"
                
                # Extract data from booking form
                full_name = booking_data.get('fullName', '').strip()
                phone = booking_data.get('phone', '').strip()
                email = booking_data.get('email', '').strip()
                destination = booking_data.get('destination', '').strip()
                number_of_travelers = int(booking_data.get('numberOfTravelers', 1))
                trip_duration = int(booking_data.get('durationDays', 0))
                start_date = booking_data.get('startDate', '').strip()
                # Compute end_date from start_date + duration (inclusive)
                try:
                    if start_date:
                        start_dt = datetime.strptime(start_date, '%Y-%m-%d')
                        # trip_duration already parsed above
                        end_dt = start_dt + timedelta(days=max(0, trip_duration - 1))
                        end_date = end_dt.strftime('%Y-%m-%d')
                    else:
                        end_date = ''
                except Exception:
                    end_date = ''
                guide_required = booking_data.get('guideRequired', 'no').strip()
                price_per_person = int(booking_data.get('pricePerPerson', 0))
                total_amount = int(booking_data.get('totalAmount', 0))
                
                # Insert into booking_requests table with new schema
                cursor.execute(
                    """
                    INSERT INTO booking_requests 
                    (transaction_id, full_name, phone, email, destination, number_of_travelers, trip_duration, start_date, end_date, guide_required, price_per_person, total_amount) 
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (transaction_id, full_name, phone, email, destination, number_of_travelers, trip_duration, start_date, end_date, guide_required, price_per_person, total_amount)
                )
                
                connection.commit()
                booking_id = cursor.lastrowid
                connection.close()
                
                # Construct receipt URL using Host header or default
                host_header = self.headers.get('Host', 'localhost:8000')
                receipt_url = f"http://{host_header}/receipt?txn={transaction_id}"
                
                print(f"[DATABASE] Booking submitted successfully! ID: {booking_id}")
                print(f"  Transaction ID: {transaction_id}")
                print(f"  Name: {full_name}")
                print(f"  Email: {email}")
                print(f"  Start Date: {start_date}")
                print(f"  End Date: {end_date}")
                print(f"  Destination: {destination}")
                print(f"  Travelers: {number_of_travelers}")
                print(f"  Duration: {trip_duration} days")
                print(f"  Price (per person): ₹{price_per_person}")
                print(f"  Total Amount: ₹{total_amount}")
                print(f"  Guide Required: {guide_required}")
                print(f"  Receipt URL: {receipt_url}")
                print()
                
                self.send_success_response(200, {
                    'message': 'Booking saved successfully!', 
                    'bookingId': booking_id,
                    'transactionId': transaction_id,
                    'receiptUrl': receipt_url
                })
                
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
    
    # Initialize the database with the updated schema
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), DB_FILENAME)
    try:
        connection = initialize_database(db_path)
        connection.close()
        print(f"[DATABASE] Initialized successfully with new schema")
    except Exception as e:
        print(f"[ERROR] Failed to initialize database: {e}")
        return
    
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
