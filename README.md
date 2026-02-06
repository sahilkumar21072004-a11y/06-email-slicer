# 📧 Email Slicer (Python)

## 📌 Introduction
The **Email Slicer** is a simple yet practical Python application that takes an email address as input and separates it into meaningful components such as the **username**, **domain name**, and **domain extension**.

Email parsing is a common real-world programming task used in **web development, authentication systems, data processing, and automation tools**.  
This project is specially designed for **beginners** to understand **string manipulation, input validation, and structured output formatting** in Python.

Even though the program is small, it demonstrates **core programming concepts** that are widely used in real software applications.

---

## 🎯 Project Objectives

The main objectives of this project are:

- To understand the **structure of an email address**
- To practice **string splitting and slicing in Python**
- To implement **basic input validation**
- To create a **useful command-line utility**
- To build a **clean beginner GitHub portfolio project**

---

## ✨ Features

### 📥 User Email Input
The program asks the user to enter an email address through the command line.

### 🔍 Basic Email Validation
- Checks whether the email contains **“@”** and **“.”**
- Prevents invalid or incomplete email formats

### ✂️ Email Parsing (Slicing)
After validation, the program extracts:

- **Username** → text before `@`  
- **Domain Name** → text between `@` and `.`  
- **Domain Extension** → text after `.`  

### 🧾 Clean Structured Output
Results are displayed in a **clear and readable format**, making the tool beginner-friendly.

---

## 🛠 Technologies Used

- **Python 3** → Core programming language  
- **String operations** → `split()`, slicing, formatting  
- **Standard input/output** → user interaction  

No external libraries are required.

---

## ▶ How to Run the Project

### Step 1: Install Python
Ensure **Python 3** is installed on your system.

Check using:

```bash
python --version
