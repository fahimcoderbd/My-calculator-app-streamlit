🧮 Streamlit Calculator App

A modular, structure-oriented calculator application built with Streamlit. This project demonstrates how to organize a Streamlit app by separating business logic, UI components, and the main execution entry point.

(Note: Ensure your logo.png is placed inside the assets folder)

🚀 Features
This calculator is designed to perform basic arithmetic operations on two numbers:

➕ Addition: Sum of two numbers.

➖ Subtraction: Difference between two numbers.

✖️ Multiplication: Product of two numbers.

➗ Division: Quotient of two numbers (includes zero-division handling).

📂 Project Structure
This project follows a modular design pattern to ensure scalability and code readability:

Plaintext

├── assets/
│   └── logo.png          # Application logo/branding
├── components.py         # Reusable UI elements (buttons, inputs)
├── logic.py              # Calculation algorithms and UI assembly logic
├── main.py               # Entry point (runs the app)
└── requirements.txt      # Project dependencies

🛠️ Installation & Setup
Follow these steps to set up the project locally.

1. Prerequisites
Ensure you have Python installed (version 3.8 or higher).

2. Clone the Repository
Bash

git clone <your-repository-url>
cd streamlit-calculator
3. Create a Virtual Environment (Recommended)
Bash

# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
4. Install Dependencies
Install Streamlit and other required packages via requirements.txt.

Bash

pip install -r requirements.txt
(Note: Your requirements.txt should minimally contain streamlit)

▶️ Usage
To start the application, run the main.py file using the Streamlit CLI:

Bash

streamlit run main.py
Once the server starts, the application will open automatically in your default web browser (usually at http://localhost:8501).

🧩 Module Breakdown
main.py
This is the execution script. It sets up the page configuration (title, icon) and calls the primary function from logic.py to render the application.

logic.py
This file acts as the controller. It handles:

Calculations: Python functions to add, subtract, multiply, and divide.

UI Assembly: It calls components from components.py and arranges them on the screen based on user interaction.

components.py
This file contains pure UI elements to keep the code clean. It defines:

Number input fields.

Operation buttons.

Layout containers (columns/tabs).

🤝 Contributing
Fork the repository.

Create a new feature branch (git checkout -b feature/NewFeature).

Commit your changes.

Push to the branch.

Open a Pull Request.