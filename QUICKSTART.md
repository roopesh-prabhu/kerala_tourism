# 🎯 Quick Start Guide - Kerala Tourism Booking System

## ✨ What Was Built

A **complete, production-ready tour booking system** with:
- ✅ Real-time dynamic pricing calculation
- ✅ Professional booking form with all fields
- ✅ Automatic transaction ID generation
- ✅ Beautiful receipt pages with PDF download
- ✅ Complete database persistence
- ✅ Admin booking dashboard

---

## 🚀 How to Start the System

### Step 1: Run the Server
```bash
cd c:\Users\FMNC LIBRARY\OneDrive\Desktop\kerala_tourism
python app.py
```

**What happens**:
- ✓ Database initializes with new schema automatically
- ✓ Server starts on a random free port (e.g., http://127.0.0.1:54321)
- ✓ Browser opens automatically to the booking page

### Step 2: Test the Booking Form
1. **Fill the form**:
   - Full Name: "John Doe"
   - Email: "john@example.com"
   - Phone: "+91 98765 43210"
   - Destination: **Select "Munnar Hills"** → Price shows: ₹4,999
   - Number of Travelers: 3
   - Duration: 5 days → End date auto-fills
   - Start Date: Any future date

2. **See Real-Time Pricing**:
   - A pricing summary panel shows:
     - Price per person: ₹4,999
     - Travelers: 3
     - Duration: 5 days
     - **TOTAL: ₹74,985**

3. **Add Traveler Details**:
   - Click "Add Traveler" to add more people (3 total for this example)
   - Fill name, food preference, stay preference for each

4. **Submit**:
   - Click "Submit Booking"
   - See confirmation with booking ID and transaction ID
   - Click **"View Receipt & Download PDF"** button

### Step 3: View Receipt
- Receipt opens in a NEW tab
- Shows professional design with:
  - Payment confirmation badge ✓
  - All booking details
  - Pricing breakdown
  - GST calculation
  - Beautiful company branding

### Step 4: Download Receipt
- Click **"📥 Download Receipt as PDF"** button
- PDF saves to your Downloads folder
- Contains all booking information

### Step 5: View Admin Dashboard
- Open: `http://127.0.0.1:PORT/view-bookings`
- Shows all bookings in a table with:
  - Transaction ID
  - Customer details
  - Destination & dates
  - Total amount paid

---

## 💰 Pricing Formula

When you change ANY of these, the total recalculates automatically:

```
TOTAL PRICE = Number of Travelers × Price per Day × Duration (Days)
```

### Example:
- **Destination**: Wayanad Wildlife (₹5,999 per person per day)
- **Travelers**: 2
- **Duration**: 4 days

**Calculation**:
- Subtotal: 2 × 5,999 × 4 = ₹47,992
- GST (5%): ₹2,399
- **TOTAL**: ₹50,391 ✓

---

## 📊 Destination Pricing Reference

| Destination | Rate |
|---|---|
| 🏔️ Munnar Hills | ₹4,999 |
| 🚤 Alleppey Houseboats | ₹1,500 |
| 🦁 Wayanad Wildlife | ₹5,999 |
| 🛕 Vadakkunatha Temple | ₹1,999 |
| ⛰️ Anamudi Hills | ₹6,999 |
| 🌳 Gavi Visit | ₹7,499 |
| 🎭 Thrissur Kalamandalam | ₹2,499 |

---

## 🎯 Key Features Explained

### 1. Real-Time Pricing Display
- Shows "Price per person per day" below destination dropdown
- Updates instantly when destination changes
- Appears as: "Price per person per day: ₹4,999"

### 2. Pricing Summary Panel
- Green-gradient panel before submit button
- Shows all pricing components:
  - Price per person
  - Number of travelers
  - Duration
  - **TOTAL** in large, bold text

### 3. Smart Date Calculation
- **Option A**: Set start date + duration → End date auto-fills
- **Option B**: Set start + end dates → Duration auto-calculates
- Max 10 days validation

### 4. Transaction ID Format
```
TXN-YYYYMMDD-XXXXXXXX
Example: TXN-20260604-A1B2C3D4
```

### 5. Receipt Features
- **Status Badge**: "✓ PAYMENT CONFIRMED" in teal
- **Confirmation Mark**: Large green checkmark
- **Payment Summary**: Breakdown with GST
- **PDF Download**: Single-click export
- **Professional Design**: Premium colors and typography

---

## 🔍 Form Validation

The system validates:
- ✓ All fields are filled
- ✓ Email is valid format
- ✓ Phone number is provided
- ✓ At least 1 traveler
- ✓ Duration is 1-10 days
- ✓ Start date is before/equal to end date
- ✓ Each traveler has a name and preferences

---

## 📱 Responsive Design

The system works perfectly on:
- 💻 **Desktop**: Full 2-column form layout
- 📱 **Tablet**: Adjusted spacing and grids
- 📲 **Mobile**: Single column optimized view

---

## 🛠️ URL Reference

| Page | URL |
|---|---|
| Booking Form | `http://127.0.0.1:PORT/` |
| Receipt | `http://127.0.0.1:PORT/receipt?txn=TXN-YYYYMMDD-XXXXXXXX` |
| Bookings Dashboard | `http://127.0.0.1:PORT/view-bookings` |

---

## 💾 Database

The system stores:
- Transaction ID (unique)
- Customer name, email, phone
- Destination, dates, travelers
- Pricing details
- Guide requirements
- Booking timestamp

**Database file**: `customer_data.sqlite3`

---

## ⚡ Pro Tips

1. **Test Different Scenarios**:
   - Test shortest trip (1 day)
   - Test longest trip (10 days)
   - Test each destination pricing
   - Test with different traveler counts

2. **PDF Receipts**:
   - PDF is downloadable multiple times
   - File named: `Kerala-Tours-Receipt-TXN-YYYYMMDD-XXXXXXXX.pdf`
   - Printable and contains all details

3. **Admin Dashboard**:
   - Shows complete booking history
   - Useful for tracking transactions
   - Displays all transaction IDs

---

## 🎨 Design Highlights

- **Premium Color Palette**:
  - Deep Forest Green (#1e4620)
  - Elegant Gold (#f4b251)
  - Cream Background (#f7f2ea)
  - Teal Accent (#1abc9c)

- **Professional Typography**:
  - Clean, modern sans-serif font
  - Readable, accessible design
  - Beautiful gradients on important elements

---

## ✅ Testing Checklist

- [ ] Server starts without errors
- [ ] Booking form loads
- [ ] Pricing updates when destination changes
- [ ] Date calculation works both ways
- [ ] Pricing summary shows correct total
- [ ] Form submits successfully
- [ ] Transaction ID appears in response
- [ ] Receipt opens in new tab
- [ ] Receipt shows all booking details
- [ ] PDF downloads successfully
- [ ] Admin dashboard shows all bookings

---

## 🆘 Troubleshooting

**Server won't start?**
- Make sure Python is installed
- Check for port conflicts

**Database errors?**
- Delete `customer_data.sqlite3`
- Server will recreate it with correct schema

**PDF download not working?**
- Clear browser cache
- Try a different browser
- Check internet connection (CDN access)

---

## 📞 Support

All files are in: `c:\Users\FMNC LIBRARY\OneDrive\Desktop\kerala_tourism\`

**Files included**:
- `app.py` - Backend server
- `script.js` - Frontend logic
- `index.html` - Booking form
- `style.css` - Styling
- `customer_db.py` - Database schema
- `customer_data.sqlite3` - Data storage (auto-created)

---

**Happy booking! 🎉**
