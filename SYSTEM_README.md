# Kerala Tourism Booking & Payment System

## 🎯 System Overview

A complete, professional tour package booking system with real-time dynamic pricing, payment processing, transaction tracking, and beautiful PDF receipt generation.

## 📋 Features

### 1. **Dynamic Real-Time Pricing**
- Automatic price calculation based on:
  - **Destination** (selected from dropdown)
  - **Number of Travelers** (user input)
  - **Duration of Trip** (in days)
- **Formula**: `Total Price = Number of Travelers × Price per Person × Duration (Days)`
- Live pricing display as user changes any field

### 2. **Destination Pricing (Per Person Per Day)**
| Destination | Rate |
|---|---|
| Munnar Hills | ₹4,999 |
| Alleppey Houseboats | ₹1,500 |
| Wayanad Wildlife | ₹5,999 |
| Vadakkunatha Temple | ₹1,999 |
| Anamudi Hills | ₹6,999 |
| Gavi Visit | ₹7,499 |
| Thrissur Kalamandalam | ₹2,499 |

### 3. **Booking Form Fields**
- Full Name (required)
- Email Address (required)
- Phone Number (required)
- Destination (dropdown with 7 options)
- Number of Travelers (1+)
- Duration in Days (1-10)
- Travel Start Date
- Travel End Date
- Guide Required (Yes/No)
- Traveler Details (name, food preference, stay preference per traveler)

### 4. **Smart Date Auto-Calculation**
- Select start date + duration → End date auto-fills
- Select start & end dates → Duration auto-calculates
- Maximum 10 days validation

### 5. **Professional Receipt System**
- **Transaction ID**: Auto-generated format `TXN-YYYYMMDD-XXXXXXXX`
- **Receipt Page**: Beautiful, modern design with:
  - Payment confirmation badge
  - Full booking details
  - Pricing breakdown
  - GST calculation (5%)
  - Professional company branding
- **PDF Download**: One-click PDF export using html2pdf.js

### 6. **Backend & Database**
- SQLite database with complete booking persistence
- Stores: Transaction ID, Customer info, Pricing details, Dates, Guide info, Booking timestamp
- Auto-incremented booking ID
- Transaction ID uniqueness enforced

### 7. **Multiple Views**
- **Booking Page**: Main form for customers
- **Receipt Page**: Professional receipt (opens in new tab)
- **Admin Dashboard** (/view-bookings): All bookings with full details and pricing

## 🚀 How to Use

### Starting the Server
```bash
python app.py
```
- Server auto-starts on a random free port (127.0.0.1)
- Browser opens automatically to the booking page

### User Journey
1. **Fill Booking Form**
   - Select destination (price shows instantly)
   - Enter number of travelers
   - Set duration or dates (auto-calculated)
   - Price updates in real-time

2. **Review Pricing Summary**
   - Before submitting, see breakdown of:
     - Price per person per day
     - Number of travelers
     - Duration
     - **Total amount**

3. **Submit Booking**
   - Form validates all required fields
   - Booking saved to database
   - Summary page displays with receipt link

4. **View Receipt**
   - Click "View Receipt & Download PDF" link
   - Opens professional receipt in new tab
   - Download as PDF with all details

### Admin Dashboard
- URL: `http://localhost:PORT/view-bookings`
- Shows all bookings with:
  - Transaction ID
  - Customer details
  - Destination & dates
  - Number of travelers
  - Total amount paid
  - Guide requirement

## 📊 Pricing Calculation Example

**Scenario**: 
- Destination: Munnar Hills (₹4,999/person/day)
- Travelers: 3 people
- Duration: 5 days

**Calculation**:
```
Subtotal = 3 × 4,999 × 5 = ₹74,985
GST (5%) = ₹3,749.25 ≈ ₹3,749
TOTAL = ₹78,734
```

## 🗄️ Database Schema

**Table**: `booking_requests`

| Column | Type | Details |
|---|---|---|
| id | INTEGER PRIMARY KEY | Auto-increment |
| transaction_id | TEXT UNIQUE | TXN-YYYYMMDD-XXXXXXXX |
| full_name | TEXT | Customer name |
| phone | TEXT | Phone number |
| email | TEXT | Email address |
| destination | TEXT | Tour destination |
| number_of_travelers | INTEGER | Count of travelers |
| trip_duration | INTEGER | Days of trip |
| start_date | TEXT | Start date (YYYY-MM-DD) |
| end_date | TEXT | End date (YYYY-MM-DD) |
| guide_required | TEXT | 'yes' or 'no' |
| price_per_person | INTEGER | Rate per traveler per day |
| total_amount | INTEGER | Final price including tax |
| booking_date | TIMESTAMP | Auto-generated timestamp |

## 🎨 Frontend Components

### index.html
- Responsive booking form with all fields
- Dynamic pricing display panel
- Real-time calculation
- Multi-tab UI (Home, Explore, Book, Summary)

### script.js
- Pricing calculation engine
- Event listeners for real-time updates
- Form validation
- Booking submission (POST to /submit_booking)
- Date auto-calculation logic

### style.css
- Premium color palette (deep green, gold, cream)
- Professional gradient backgrounds
- Responsive design (mobile-first)
- Pricing panel styling
- Form styling and animations

## ⚙️ Backend Endpoints

### POST `/submit_booking`
**Request Body**:
```json
{
  "fullName": "John Doe",
  "email": "john@example.com",
  "phone": "+91 98765 43210",
  "destination": "Munnar Hills",
  "numberOfTravelers": 3,
  "durationDays": 5,
  "startDate": "2026-06-15",
  "endDate": "2026-06-20",
  "pricePerPerson": 4999,
  "totalAmount": 78734,
  "guideRequired": "yes",
  "guideSpecialist": "Asha - Naturalist"
}
```

**Response**:
```json
{
  "message": "Booking saved successfully!",
  "bookingId": 1,
  "transactionId": "TXN-20260604-A1B2C3D4",
  "receiptUrl": "http://127.0.0.1:PORT/receipt?txn=TXN-20260604-A1B2C3D4"
}
```

### GET `/receipt?txn=TRANSACTION_ID`
- Renders professional receipt page
- Fetches booking details from database
- Displays GST calculation
- Shows PDF download button

### GET `/view-bookings`
- Admin dashboard
- Lists all bookings with full details
- Shows transaction IDs and amounts

## 📱 Responsive Design

- **Desktop**: Full multi-column layout
- **Tablet**: Adjusted spacing and grids
- **Mobile**: Single column, optimized touch targets

## 🔐 Security Features

- Transaction ID uniqueness (prevents duplicates)
- Server-side validation of all fields
- SQLite with parameterized queries (SQL injection prevention)
- CORS headers for API compatibility
- JSON-based communication

## 📦 Dependencies

- **Frontend**: 
  - Vanilla JavaScript (no frameworks)
  - html2pdf.js for PDF generation
  - Google Fonts (Inter)

- **Backend**:
  - Python 3.x
  - sqlite3 (built-in)
  - http.server (built-in)
  - socketserver (built-in)

## 🐛 Troubleshooting

### Port already in use
- Server automatically finds a free port
- No manual port configuration needed

### Database errors
- Delete `customer_data.sqlite3` to reset
- New database with correct schema auto-creates on server start

### PDF download not working
- Ensure html2pdf.js CDN is accessible
- Check browser console for errors

## 📈 Future Enhancements

- Payment gateway integration (Razorpay/Stripe)
- Email receipts to customers
- SMS booking confirmations
- Booking modifications/cancellations
- Customer login system
- Discount codes
- Seasonal pricing
- Guide availability calendar
- Multi-language support

## 👨‍💼 Admin Features

- View all bookings
- Export booking data
- Search/filter bookings
- Transaction tracking
- Revenue reports

---

**Version**: 1.0  
**Last Updated**: June 4, 2026  
**Status**: ✅ Production Ready
