# 🪐 Expense Galaxy - Visual Finance Tracker

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Kivy](https://img.shields.io/badge/Kivy-2.3.0-green.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Track your finances across the universe! 🌌**

A creative mobile-first finance management application that visualizes your expenses as floating planets in an interactive galaxy.

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Screenshots](#-screenshots) • [Contributing](#-contributing)

</div>

---

## 📖 About

**Expense Galaxy** transforms the mundane task of expense tracking into an engaging visual experience. Instead of traditional charts and graphs, your spending categories appear as animated planets orbiting in a cosmic galaxy. The size of each planet represents your spending in that category, making it instantly clear where your money is going.

Built with Python (Kivy/KivyMD) for the frontend and MySQL for robust data persistence, this application combines functionality with an immersive, galaxy-themed user interface.

## ✨ Features

### 🔐 User Management
- Secure user registration and authentication
- SHA-256 password hashing
- Personal data isolation per user account

### 💰 Financial Tracking
- **Income Management**: Track multiple income sources
- **Expense Tracking**: Record expenses with categories, dates, and notes
- **Real-time Balance**: Instant calculation of income, expenses, and balance
- **8 Pre-defined Categories**: Food, Transport, Bills, Shopping, Entertainment, Health, Education, Others

### 🌌 Galaxy Visualization
- **Interactive Planet System**: Each expense category rendered as a unique planet
- **Dynamic Sizing**: Planet size grows proportionally with spending
- **Color-coded Categories**: Visual distinction with vibrant colors
- **Orbital Animation**: Planets orbit around a central sun
- **Glow Effects**: Beautiful lighting effects for enhanced visuals

### 📊 Financial Reports
- **Monthly Summaries**: View total income, expenses, and balance
- **Category Breakdown**: Percentage-based spending analysis
- **Recent Transactions**: Quick access to latest financial activities
- **Visual Indicators**: Color-coded cards and progress indicators

### 🎨 User Interface
- **Dark Galaxy Theme**: Immersive cosmic design
- **Material Design**: Modern UI components with KivyMD
- **Smooth Transitions**: Fade animations between screens
- **Responsive Layout**: Optimized for mobile devices
- **Intuitive Navigation**: Easy-to-use interface

## 📸 Screenshots

<div align="center">

### Login Screen
<img src="screenshots/login.png" alt="Login Screen" width="300"/>

*Beautiful galaxy-themed login with animated stars*

---

### Dashboard
<img src="screenshots/dashboard.png" alt="Dashboard" width="300"/>

*Real-time balance cards showing income, expenses, and balance*

---

### Galaxy View
<img src="screenshots/galaxy.png" alt="Galaxy View" width="300"/>

*Interactive visualization with planets representing spending categories*

---

### Add Transaction
<img src="screenshots/add_transaction.png" alt="Add Transaction" width="300"/>

*Easy-to-use form for adding income and expenses*

---

### Reports
<img src="screenshots/reports.png" alt="Reports" width="300"/>

*Detailed financial insights and transaction history*

</div>

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- MySQL Server 8.0 or higher
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/kushanlaksitha/expense-galaxy.git
cd expense-galaxy
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Setup MySQL Database

1. Start your MySQL server
2. Login to MySQL:

```bash
mysql -u root -p
```

3. Create and setup the database:

```bash
mysql -u root -p < database.sql
```

Or manually execute the `database.sql` file in MySQL Workbench.

### Step 5: Configure Database Connection

If your MySQL credentials are different from the default, edit `database.py`:

```python
self.connection = mysql.connector.connect(
    host='localhost',
    user='your_username',      # Change this
    password='your_password',  # Change this
    database='expense_galaxy'
)
```

### Step 6: Run the Application

```bash
python main.py
```

## 📁 Project Structure

```
ExpenseGalaxy/
│
├── main.py                      # Application entry point
├── database.py                  # Database operations handler
├── requirements.txt             # Python dependencies
├── database.sql                 # MySQL database schema
├── README.md                    # Project documentation
│
├── screens/                     # UI screen modules
│   ├── __init__.py
│   ├── login_screen.py         # Login interface
│   ├── register_screen.py      # Registration interface
│   ├── dashboard_screen.py     # Main dashboard
│   ├── galaxy_screen.py        # Galaxy visualization
│   ├── add_transaction_screen.py  # Transaction form
│   └── reports_screen.py       # Financial reports
│
└── screenshots/                 # Application screenshots
    ├── login.png
    ├── dashboard.png
    ├── galaxy.png
    ├── add_transaction.png
    └── reports.png
```

## 💻 Usage

### First Time Setup

1. **Launch the Application**
   ```bash
   python main.py
   ```

2. **Create an Account**
   - Click "Create New Account"
   - Enter username, email, and password (min 6 characters)
   - Click "Create Account"

3. **Login**
   - Enter your credentials
   - Click "Launch Into Galaxy"

### Adding Transactions

#### Add Expense:
1. From dashboard, click **"💰 Add Transaction"**
2. Keep "Expense" selected (default)
3. Enter the amount
4. Select a category (Food, Transport, etc.)
5. Choose the date
6. Add optional notes
7. Click "Add Transaction"

#### Add Income:
1. Click **"💰 Add Transaction"**
2. Switch to "Income"
3. Enter the amount
4. Enter income source (e.g., "Salary", "Freelance")
5. Choose the date
6. Add optional notes
7. Click "Add Transaction"

### Viewing Your Galaxy

1. From dashboard, click **"🪐 View Galaxy"**
2. See your expenses visualized as planets
3. Larger planets = higher spending
4. Different colors = different categories
5. Planets orbit around the central sun

### Checking Reports

1. Click **"📊 View Reports"**
2. View monthly summary cards
3. Check category breakdown with percentages
4. Review recent transaction history

### Navigating the App

- **Back Button**: Top-left on most screens
- **Logout**: Top-right on dashboard
- **Dashboard**: Central hub for all features

## 🛠️ Technologies Used

- **Python 3.8+**: Core programming language
- **Kivy 2.3.0**: Cross-platform GUI framework
- **KivyMD 1.2.0**: Material Design components
- **MySQL 8.0+**: Relational database
- **mysql-connector-python**: Database connectivity

## 🎯 Key Features Breakdown

| Feature | Description |
|---------|-------------|
| **Visual Finance** | Expenses rendered as planets in 3D space |
| **Category System** | 8 pre-defined spending categories |
| **Real-time Updates** | Instant balance calculations |
| **Secure Auth** | SHA-256 password encryption |
| **Monthly Reports** | Comprehensive financial insights |
| **Date Picker** | Easy transaction date selection |
| **Responsive UI** | Optimized for mobile and desktop |

## 🔧 Configuration

### Changing Window Size

Edit `main.py`:

```python
Window.size = (400, 700)  # Width, Height in pixels
```

### Adding Custom Categories

Edit `database.sql` before initial setup:

```sql
INSERT INTO categories (category_name, planet_color, icon_name) VALUES
('Your Category', '#FF5733', 'icon-name');
```

### Theme Customization

Modify color schemes in individual screen files:
- Background colors: Edit canvas colors
- Button colors: Change `md_bg_color` values
- Text colors: Adjust `color` properties

## 🐛 Troubleshooting

### Database Connection Issues

**Problem**: `Error connecting to MySQL`

**Solution**:
- Verify MySQL is running: `systemctl status mysql` (Linux) or check Services (Windows)
- Check credentials in `database.py`
- Ensure database exists: `SHOW DATABASES;` in MySQL

### Module Import Errors

**Problem**: `ModuleNotFoundError`

**Solution**:
```bash
pip install --upgrade -r requirements.txt
```

### Display Issues

**Problem**: UI elements overlapping or not visible

**Solution**:
- Adjust window size in `main.py`
- Update KivyMD: `pip install --upgrade kivymd`
- Check screen resolution compatibility

### Type Errors

**Problem**: `TypeError: unsupported operand type`

**Solution**: Ensure you're using the latest version of `database.py` with proper float conversions.

## 🚀 Future Enhancements

- [ ] Budget alerts and notifications
- [ ] PDF/CSV export functionality
- [ ] Recurring transaction automation
- [ ] Multi-currency support
- [ ] Cloud synchronization
- [ ] Enhanced planet animations (rotation, orbits)
- [ ] AI-powered spending insights
- [ ] Savings goals tracking
- [ ] Dark/Light theme toggle
- [ ] Biometric authentication

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/AmazingFeature
   ```
3. **Commit your changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```
4. **Push to the branch**
   ```bash
   git push origin feature/AmazingFeature
   ```
5. **Open a Pull Request**

### Contribution Guidelines

- Follow PEP 8 style guide for Python code
- Add comments for complex logic
- Test thoroughly before submitting
- Update README if adding new features

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**Kushan Kumarasiri**

- GitHub: [@kushanlaksitha](https://github.com/kushanlaksitha)
- Email: kushanlaksitha32@gmail.com

## 🙏 Acknowledgments

- Kivy Team for the amazing framework
- KivyMD for Material Design components
- MySQL for robust database solutions
- All contributors and users of Expense Galaxy

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Troubleshooting](#-troubleshooting) section
2. Open an issue on [GitHub Issues](https://github.com/kushanlaksitha/expense-galaxy/issues)
3. Contact via email: kushanlaksitha32@gmail.com

## 🚀 Quick Start Commands

```bash
# Clone the repository
git clone https://github.com/kushanlaksitha/expense-galaxy.git
cd expense-galaxy

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Setup database
mysql -u root -p < database.sql

# Run the application
python main.py
```

## 📊 Database Schema

```sql
- users          # User accounts
- categories     # Expense categories
- income         # Income records
- expenses       # Expense records
- budgets        # Budget limits
```

## ⭐ Show Your Support

If you found this project helpful, please consider:

- Giving it a ⭐ on [GitHub](https://github.com/kushanlaksitha/expense-galaxy)
- Sharing it with others
- Contributing to its development
- Reporting bugs and suggesting features

---

<div align="center">

**Made with ❤️ and ☕ by Kushan Kumarasiri**

*Track your finances across the universe! 🌌*

[![GitHub stars](https://img.shields.io/github/stars/kushanlaksitha/expense-galaxy?style=social)](https://github.com/kushanlaksitha/expense-galaxy/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/kushanlaksitha/expense-galaxy?style=social)](https://github.com/kushanlaksitha/expense-galaxy/network/members)

