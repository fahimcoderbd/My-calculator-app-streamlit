
import streamlit as st
from PIL import Image
from logic import Calculator

mycalc = Calculator()

class Components:
    def __init__(self):
        self.title_data = "My calculator"
        self.version = "1.0"
        self.author = "Fahim Abrar"
        self.colums = 2
        self.logo = "assets/logo.png"
    
    def setup(self):
        st.set_page_config(
            page_title=self.title_data,
            page_icon="🔢",
            layout="centered",
            initial_sidebar_state="expanded"
        )

    def app_logo(self):
        logo = Image.open(self.logo)
        return logo

    def title(self):
        st.title(self.title_data)
    
    def success(self, data):
        st.success(data)

    def sidebar(self):
        st.sidebar.image(self.app_logo(), width=120)
        st.sidebar.title(self.title_data)
        st.sidebar.success(f"Version: {self.version}")
        st.sidebar.success(f"Author: {self.author}")
       
    def number(self, label, min_value, max_value, step):
        return st.number_input(label, min_value=min_value, max_value=max_value, step=step)

    def button(self, label):
        return st.button(label)
    
    def buttons_zone(self):
        left, right = st.columns(self.colums)
        
        with left:
            plus = self.button("Add (+)")
            minus = self.button("Subtract (-)")
        
        with right:
            multiply = self.button("Multiply (x)")
            divide = self.button("Divide (/)")

        return plus, minus, multiply, divide
    

    def calculate(self, a, b):
        add_btn, sub_btn, mul_btn, div_btn = self.buttons_zone()
        if add_btn:
            result = mycalc.add(a, b)
            self.success(f"The result is: {result}")
        if sub_btn:
            result = mycalc.subtract(a, b)
            self.success(f"The result is: {result}")
        if mul_btn:
            result = mycalc.multiply(a, b)
            self.success(f"The result is: {result}")
        if div_btn:
            try:
                result = mycalc.divide(a, b)
                self.success(f"The result is: {result}")
            except ValueError as e:
                self.success(str(e))
