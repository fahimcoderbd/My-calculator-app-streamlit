# 🧮 Streamlit Calculator App

A **clean, modular, and beginner-friendly calculator application** built with **Streamlit**. This project demonstrates **good project structure**, **separation of concerns**, and **scalable design**, making it ideal for learning, showcasing, or extending into larger Streamlit apps.

> ✅ Perfect for beginners who want to learn **real-world Python project organization**

---

## 🚀 Features

This calculator performs basic arithmetic operations on two numbers with proper validation:

* ➕ **Addition** – Calculates the sum of two numbers
* ➖ **Subtraction** – Calculates the difference
* ✖️ **Multiplication** – Calculates the product
* ➗ **Division** – Safely handles division (prevents division by zero)

Additional highlights:

* Modular file structure
* Reusable UI components
* Clean and readable code
* Easy to extend with more operations

---

## 📂 Project Structure

The project follows a **modular design pattern**, keeping logic, UI, and execution separate.

```plaintext
streamlit-calculator/
├── assets/
│   └── logo.png          # Application logo / branding
├── components.py         # Reusable UI components (inputs, buttons)
├── logic.py              # Business logic + UI orchestration
├── main.py               # Application entry point
└── requirements.txt      # Project dependencies
```

> ⚠️ Make sure `logo.png` is placed inside the `assets/` folder

---

## 🛠️ Installation & Setup

### 1️⃣ Prerequisites

* Python **3.8 or higher**
* pip (Python package manager)

Check your Python version:

```bash
python --version
```

---

### 2️⃣ Clone the Repository

```bash
git clone <your-repository-url>
cd streamlit-calculator
```

---

### 3️⃣ Create a Virtual Environment (Recommended)

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Minimal `requirements.txt`:

```plaintext
streamlit
```

---

## ▶️ Running the Application

Start the Streamlit app using:

```bash
streamlit run main.py
```

After running the command:

* Streamlit will start a local server
* The app will open automatically in your browser
* Default URL: **[http://localhost:8501](http://localhost:8501)**

---

## 🧩 Module Breakdown

### 🔹 `main.py`

* Entry point of the application
* Sets page configuration (title, icon, layout)
* Calls the main render function from `logic.py`

---

### 🔹 `logic.py`

Acts as the **controller layer**:

* Contains calculation functions
* Handles user interactions
* Connects UI components with business logic
* Controls layout and app flow

---

### 🔹 `components.py`

Contains **pure UI components**:

* Number input fields
* Operation buttons
* Column-based layouts

> Keeps UI reusable and logic-free

---

## 🧠 Learning Outcomes

By building this project, you learn:

* How to structure a real-world Streamlit app
* Why separation of logic and UI matters
* How to write reusable components
* Clean coding practices for Python projects

---

## 🌱 Future Improvements (Ideas)

* Add scientific calculator functions
* Keyboard input support
* Calculation history
* Dark / Light mode toggle
* Convert into a desktop app

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch:

   ```bash
   git checkout -b feature/NewFeature
   ```
3. Commit your changes
4. Push to your branch
5. Open a Pull Request

---

## 📜 License

This project is open-source and free to use for learning and personal projects.

---

### 👨‍💻 Developer

**Fahim Abrar**
Python Developer | Streamlit Learner

> *“Build small, learn deep, grow fast.”* 🚀
