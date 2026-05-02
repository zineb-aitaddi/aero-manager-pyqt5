# Aero Manager - PyQt5 Desktop Application

Aero Manager is a desktop application developed with **Python** and **PyQt5** as part of a university group project in the aeronautical field.

The application provides three main interfaces: flight registration, fuel calculation, and airline ticket booking.

---

## Project Overview

Aero Manager is designed to simulate basic airline management features through a modern graphical user interface.

The application allows users to:

- Register a new flight
- Calculate the required fuel for a flight
- Book an airline ticket and calculate the total price
- Navigate between different modules using tabs
- Use interactive GUI components such as buttons, forms, sliders, checkboxes, radio buttons, combo boxes, and message boxes

---

## Features

### 1. Flight Registration

This module allows the user to enter and validate flight information such as:

- Flight number
- Airline company
- Departure airport
- Arrival airport
- Departure time
- Aircraft type
- Number of passengers
- Flight class
- Flight options and services
- Flight status

### 2. Fuel Calculator

This module calculates the required fuel for a flight based on:

- Aircraft type
- Distance
- Flight speed
- Headwind
- Safety reserve percentage
- Fuel available on board

The result shows:

- Flight duration
- Required fuel
- Required fuel with reserve
- Remaining fuel
- Flight feasibility verdict

### 3. Ticket Booking

This module allows users to simulate an airline ticket reservation.

It includes:

- Passenger information
- Destination selection
- Flight date
- Travel class
- Extra options
- Number of bags
- Total ticket price calculation

---

## Technologies Used

- Python
- PyQt5
- Qt Widgets
- GUI Programming
- Object-Oriented Programming

---

## Application Interface

The application uses a modern light theme with:

- Clear and readable design
- Tab-based navigation
- Styled buttons and forms
- Custom application icon
- Organized user interface

---

## Screenshots

### Flight Registration Interface

![Flight Registration](screenshots/enrengistrement-vol.png)

### Fuel Calculator Interface

![Fuel Calculator](screenshots/calculateur-carburant.png)

### Ticket Booking Interface

![Ticket Booking](screenshots/reservation-billet.png)

---

## Project Structure

```text
aero-manager-pyqt5/
│
├── main.py
├── icone_aero.ico
├── README.md
├── requirements.txt
├── .gitignore
│
└── screenshots/
    ├── interface-vol.png
    ├── calculateur-carburant.png
    └── reservation-billet.png
```

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/aero-manager-pyqt5.git
```

### 2. Go to the project folder

```bash
cd aero-manager-pyqt5
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

---

## Requirements

The project requires the following Python library:

```text
PyQt5
```

You can install it manually using:

```bash
pip install PyQt5
```

---

## Contributors

This project was developed by:

- **Zineb Ait Addi** — Flight Registration Interface
- **Anas Iazza** — Fuel Calculator Interface
- **Mohamed Ait Bakadir** — Ticket Booking Interface

---

## Project Context

This application was created as part of a **university group project**.

The main objective was to practice graphical user interface development using **PyQt5** and to apply object-oriented programming concepts in Python.

---

## Skills Demonstrated

- Python programming
- PyQt5 GUI development
- Object-oriented programming
- User interface design
- Form validation
- Event handling
- Group project collaboration

---

## License

This project is for educational purposes.

---

## Aero Manager

A simple and modern desktop application for aeronautical management using Python and PyQt5.