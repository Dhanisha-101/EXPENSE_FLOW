# ExpenseFlow — Expense & Cashflow Tracker (Flask + React)

A full-stack Personal Financial & Expense Tracker web application built with **Flask** (Python backend) and **React** (Vite + Tailwind CSS frontend). Supports dual-ledger tracking for **Credit (Income)** and **Debit (Expense)** transactions, live net balance calculations, category breakdowns, financial analytics, dynamic filtering, search, and CSV export.

---

## Key Features

- 🟢 **Credit (+ Income)** & 🔴 **Debit (- Expense)** transaction management
- 📊 **Real-time Balance Dashboard**: Net Balance, Total Credits, Total Debits, and Net Savings Rate
- 📈 **Visual Financial Analytics**:
  - Monthly Cash Flow comparison (Income vs Expense)
  - Category-wise expense distribution with colored progress bars
  - Payment method usage breakdown
- 🔍 **Search & Multi-Filter**:
  - Filter by Type (All / Credits only / Debits only)
  - Filter by Category (Food, Rent, Salary, Freelance, etc.)
  - Filter by Date Range (From & To)
  - Sort by Date (Newest/Oldest), Amount (Highest/Lowest), or Title
- ⚡ **Interactive Modals**:
  - Add / Edit Transaction modal with quick title suggestions and category auto-switching
  - Delete confirmation dialog
  - Instant Toast feedback notifications
- 📥 **Data Export & Demo Seeder**:
  - Export all transaction records to CSV
  - 1-click Demo Data loader with realistic sample transactions

---

## Project Structure

```
├── backend/
│   ├── .venv/               # Virtual environment with Python 3.12 & dependencies
│   ├── app.py               # Flask REST API routes & business logic
│   ├── database.py          # SQLite database connection & schema
│   ├── models.py            # Data models & category presets
│   ├── test_api.py          # Automated unit test suite
│   ├── expenses.db          # Local SQLite database file
│   └── requirements.txt     # Flask & Flask-CORS
├── frontend/
│   ├── src/
│   │   ├── components/      # Navbar, SummaryCards, Filters, List, Charts, Modals
│   │   ├── utils/           # Currency, Date, and Category formatters
│   │   ├── api.js           # REST API client
│   │   ├── App.jsx          # Root dashboard component
│   │   ├── index.css        # Tailwind directives & glassmorphic styling
│   │   └── main.jsx         # React DOM root
│   ├── package.json         # React 18, Vite, Tailwind CSS, Lucide React
│   ├── vite.config.js       # Vite proxy to Flask backend
│   └── tailwind.config.js   # Tailwind theme config
├── run_app.py               # One-command dual-server launcher
└── README.md
```

---

## Quick Start Guide

### Option 1: One-Command Launcher

From the project root folder:

```bash
python run_app.py
```
*(Or use `backend\.venv\Scripts\python.exe run_app.py`)*

This starts both the Flask backend (`http://127.0.0.1:5000`) and the Vite React frontend (`http://localhost:5173`) simultaneously.

---

### Option 2: Running Individually

#### 1. Backend (Flask)
```bash
cd backend
.venv\Scripts\python.exe app.py
```
Backend API will be live at: `http://127.0.0.1:5000`

#### 2. Frontend (React)
```bash
cd frontend
npm run dev
```
Open your browser at: `http://localhost:5173`

---

## API Endpoints Reference

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/health` | Health check endpoint |
| `GET` | `/api/categories` | List standard Credit and Debit categories |
| `GET` | `/api/transactions` | Query transactions (supports `type`, `category`, `search`, `start_date`, `end_date`, `sort_by`, `order`) |
| `POST` | `/api/transactions` | Create a new Credit or Debit entry |
| `GET` | `/api/transactions/<id>` | Fetch single transaction |
| `PUT` | `/api/transactions/<id>` | Update an existing transaction |
| `DELETE` | `/api/transactions/<id>` | Delete a transaction |
| `GET` | `/api/summary` | Retrieve net balance, total income/expense, and analytics |
| `POST` | `/api/seed` | Seed or reset demo transactions |
| `GET` | `/api/export` | Download transactions as CSV |

---

## Running Backend Unit Tests

To run the automated test suite:

```bash
cd backend
.venv\Scripts\python.exe test_api.py
```
