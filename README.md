# SwiftRide Taxi Booking System

A complete taxi booking management system built with Python and Tkinter GUI, developed as a Year 1 university project.

## 🏆 Achievement
This project earned **95%** in my final assessment, demonstrating excellence in software design and implementation.

## 🚖 Overview

SwiftRide is a desktop application that facilitates taxi booking and management with multi-user support. The system provides separate interfaces for Customers, Drivers, and Administrators with role-based functionality.

## ✨ Features

### 👥 Multi-Role Access
- **Customer Portal**: Register, book rides, view/edit bookings, cancel rides
- **Driver Portal**: View assigned bookings, mark trips as completed
- **Admin Portal**: Manage all bookings, assign drivers, oversee system operations

### 🎯 Core Functionality
- User registration and authentication
- Taxi booking with car selection (Toyota Prius, Honda Civic, Ford Focus, etc.)
- Real-time booking management
- Payment simulation system
- JSON-based data persistence
- Interactive GUI with Tkinter

## 🛠️ Technologies Used

- **Python 3.x** - Core programming language
- **Tkinter** - GUI framework
- **PIL (Pillow)** - Image handling
- **JSON** - Data storage and management
- **re** - Regular expressions for validation

## 📁 Project Structure
Python_Project/
    ├── app.py # Main application file
    ├── car.png # Application icon
    ├── Customer.json # Customer data storage
    ├── Bookings.json # Booking records
    ├── Drivers.json # Driver information
├── Admin.json # Administrator data
├── README.md # Project documentation
└── LICENSE # MIT License
## 🚀 Installation & Setup

### Prerequisites
- Python 3.x installed
- Tkinter (usually comes with Python)
- Pillow library for image handling

### Installation Steps
Clone the repositor and run the file:
   ```bash
   git clone https://github.com/AishaPro/Python_Project.git
   cd Python_Project
   python app.py
   ```