<div align="center">
  
# 🧠 MindFlow
**Daily Mindfulness & Focus Journal**

A beautifully designed, premium single-screen application for capturing your thoughts. <br>
Built for the **CSM 357: Human-Computer Interaction** Final Term Project.

<br>

[![Python Version](https://img.shields.io/badge/Python-3.8+-blue.svg?style=for-the-badge&logo=python)](https://www.python.org)
[![Framework](https://img.shields.io/badge/GUI-CustomTkinter-blueviolet.svg?style=for-the-badge&logo=python)](https://github.com/TomSchimansky/CustomTkinter)
[![License: MIT](https://img.shields.io/badge/License-MIT-success.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

<br>
</div>

---

## 🌟 The Vision

MindFlow isn't just another to-do list. It's a **personal focus journal** designed to encourage intentional and mindful note-taking. 

By applying core principles of Human-Computer Interaction (HCI), MindFlow delivers a premium, distraction-free experience that solves the everyday problem of cognitive overload.

---

## ✨ Features

- 📝 **Frictionless Capture** – Add thoughts instantly with a clean, focused input field.
- 🌓 **Ambient Dark Mode** – Seamlessly toggle between curated Light and Dark themes.
- 🕒 **Timeline View** – Thoughts are organized chronologically with timestamps.
- 🔔 **Smart Notifications** – Auto-dismissing toast messages provide subtle, clear feedback.
- 🛡️ **Error Prevention** – Built-in safeguards against duplicate entries and empty inputs.
- 🗑️ **Safe Deletion** – Confirmation dialogs prevent accidental data loss.

---

## 🎯 HCI Principles in Action

The cornerstone of MindFlow is its adherence to **seven core HCI principles** (exceeding the project requirement of five). 

<details open>
<summary><b>1. Visibility of System Status</b></summary>
<br>
The system always keeps users informed. Toast notifications (`"✓ Thought captured!"`, `"✕ Entry removed"`) provide immediate feedback. A live badge and a dynamic status bar at the bottom display exactly how many thoughts are currently captured.
</details>

<details open>
<summary><b>2. Consistency & Standards</b></summary>
<br>
MindFlow uses a uniform design language. Buttons share the same corner radius, font, and sizing. A primary accent color (`#6C63FF`) indicates interactivity, and universally recognized standard iconography (`＋`, `✕`, `☀️`, `🌙`) is used throughout.
</details>

<details open>
<summary><b>3. Error Prevention</b></summary>
<br>
Careful design prevents problems before they occur. The **"Add"** button is dynamically disabled when the input is empty. The system trims whitespace and actively detects duplicate entries, warning the user rather than cluttering the journal.
</details>

<details open>
<summary><b>4. Recognition Rather Than Recall</b></summary>
<br>
Everything the user needs is visible at a glance on a **single screen**. The placeholder text (`"What's on your mind?"`) tells the user exactly what to do. Clear, descriptive labels are used instead of ambiguous icons.
</details>

<details open>
<summary><b>5. User Control & Freedom</b></summary>
<br>
Mistakes happen, so MindFlow provides a clearly marked emergency exit. Deleting an item triggers a **confirmation dialog**, allowing users to cancel the action effortlessly.
</details>

<details open>
<summary><b>6. Aesthetic & Minimalist Design</b></summary>
<br>
The interface contains zero irrelevant information. It features a clean vertical layout, generous whitespace, and a curated color palette harmonious to the eye. Every visible element serves a distinct purpose.
</details>

<details open>
<summary><b>7. Clear Feedback</b></summary>
<br>
Interactive elements physically respond to the user. Item cards subtly change color on hover. Action buttons respond to mouse proximity. Toast notifications use contextual icons (`✓`, `✕`, `⚠`) and auto-dismiss to keep the interface clean.
</details>

---

## 🛠️ Technical Implementation

### System Architecture
MindFlow is built as a single-file application (`mindflow.py`) ensuring maximum portability and straightforward execution. 

### Data Storage
Adhering to the project requirement to focus on UI rather than backend complexity, MindFlow utilizes **in-memory storage**. Data is securely managed within a Python list (`self.items`) during the application's runtime.

### Project Requirements Checklist
- [x] Python GUI application
- [x] Solves an everyday problem (Mindful Note-taking)
- [x] Single-screen interface
- [x] Add, Delete, and View functionality
- [x] Mandatory **Dark Mode Toggle**
- [x] Demonstrates 5+ HCI Principles

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or newer

### Installation

1. **Clone or Download** this repository.
2. **Install the required UI framework:**
   ```bash
   pip install customtkinter
   ```
   *(Note for Linux users: You may need to use `pip install --break-system-packages customtkinter` if you encounter a PEP 668 warning).*

### Running the App

Navigate to the project directory in your terminal and run:

**Windows:**
```cmd
python mindflow.py
```

**macOS / Linux:**
```bash
python3 mindflow.py
```

---

## 📹 Demo Video Guidelines

For the final submission, ensure your 1-minute demo video covers the following flow:

1. **Launch & Empty State:** Show the initial clean interface.
2. **Capture Thoughts:** Add 2 to 3 thoughts; point out the toast notifications and the live counter.
3. **Error Prevention:** Attempt to add an empty thought and a duplicate thought to demonstrate the safeguards.
4. **User Control:** Click delete, show the confirmation dialog, and safely remove the item.
5. **Theme Switching:** Toggle between Light and Dark mode.
6. **HCI Summary:** Briefly voice over the HCI principles demonstrated (Visibility, Consistency, Error Prevention, etc.).

---
<div align="center">
<i>Built with focus for Kwame Nkrumah University of Science and Technology</i>
</div>
