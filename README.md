# 🧠 MindFlow — Daily Mindfulness & Focus Journal

> **CSM 357: Human-Computer Interaction — Final Term Project**  
> Kwame Nkrumah University of Science and Technology  
> Department of Computer Science

---

## 📋 Project Overview

**MindFlow** is a single-screen Python GUI application that allows users to capture, view, and manage their daily thoughts, tasks, and reflections. Built with **CustomTkinter**, the application prioritizes usability, clear interaction design, and thoughtful interface layout — the three core focus areas of this assignment.

Rather than a generic to-do list, MindFlow frames the experience as a **personal focus journal**, encouraging intentional and mindful note-taking — solving a real everyday problem.

---

## ✅ How MindFlow Fulfills Every Project Requirement

### 1. Programming Requirement

| Requirement | How It's Fulfilled |
|---|---|
| Must be a Python GUI application | ✅ Built entirely in Python 3 |
| Should solve an everyday problem | ✅ Manages daily thoughts, tasks, and notes — a journaling/note-taking tool |
| May use any Python GUI framework | ✅ Uses **CustomTkinter** (modern themed wrapper over Tkinter, listed as a recommended library) |

### 2. Application Description — Core Functionality

The assignment requires that, at minimum, the system allows the user to **add an item**, **delete an item**, and **view all items**:

| Required Feature | Implementation in MindFlow |
|---|---|
| **Add an item** | Users type a thought into the input field and press the **"＋ Add"** button or hit **Enter**. The thought is added to the journal with an automatic timestamp. |
| **Delete an item** | Each item card has a **"✕" delete button**. Clicking it opens a **confirmation dialog** (demonstrating User Control & Freedom) before permanently removing the entry. |
| **View all items** | All captured thoughts are displayed in a **scrollable card list**, ordered newest-first. Each card shows the thought text and the time it was captured. |

### 3. Data Storage

| Requirement | How It's Fulfilled |
|---|---|
| No database required | ✅ All items are stored in a **Python list** (`self.items`) while the application is running |
| Focus on UI, not backend | ✅ No external database, no file I/O — pure in-memory storage |

### 4. Interface Structure — Single Screen

| Requirement | How It's Fulfilled |
|---|---|
| Must contain **one single screen** | ✅ The entire application operates on a single window — no page navigation, no popups (except the delete confirmation) |
| All features accessible from this screen | ✅ Add, delete, view, dark mode toggle, and status information are all visible and reachable from the one screen |
| Must include an input field | ✅ `CTkEntry` with placeholder text *"What's on your mind?"* |
| Must include an add button | ✅ `"＋ Add"` button, clearly labeled, positioned next to the input |
| Must include a list area | ✅ `CTkScrollableFrame` displaying all items as styled cards |
| Must include a delete button | ✅ Each item card has its own `"✕"` delete button |
| Layout must be clear and organized | ✅ Clean vertical layout: Header → Input → Items List → Status Bar, with generous whitespace and consistent spacing |

### 5. Mandatory Feature — Dark Mode Toggle

| Requirement | How It's Fulfilled |
|---|---|
| Must include a Dark Mode Toggle | ✅ A **CTkSwitch** toggle in the header, always accessible |
| Must switch between Light Mode and Dark Mode | ✅ Seamlessly switches the entire UI between curated light and dark color palettes |
| Demonstrates accessibility awareness | ✅ The toggle icon changes contextually (☀️ for light, 🌙 for dark) providing clear visual feedback |

**Light Mode palette:** Warm whites and soft greys (`#F5F5F7` background, `#FFFFFF` cards)  
**Dark Mode palette:** Deep blues and dark greys (`#0D0D11` background, `#1C1C1E` cards)

---

## 🎯 HCI Principles Applied (7 Principles — Exceeds the 5 Minimum)

The assignment requires the interface to clearly demonstrate **at least five HCI principles**. MindFlow demonstrates **seven**:

### Principle 1: Visibility of System Status

> *"The system should always keep users informed about what is going on."*

- **Toast notifications** appear for every user action:
  - `"✓ Thought captured!"` — when an item is added
  - `"✕ Entry removed"` — when an item is deleted
  - `"⚠ This thought is already noted!"` — when a duplicate is attempted
- **Live item count badge** next to "Your Thoughts" heading updates in real-time
- **Status bar** at the bottom displays a contextual message:
  - `"✨ Your journal is empty — start capturing thoughts!"` — when empty
  - `"🧠 3 thoughts captured"` — when items exist

### Principle 2: Consistency & Standards

> *"Users should not have to wonder whether different words, situations, or actions mean the same thing."*

- **Uniform button styling** — all buttons share the same corner radius, font, and sizing
- **Consistent color palette** — primary accent color (`#6C63FF`) used throughout for interactive elements
- **Standard iconography** — universally recognized symbols: `＋` for add, `✕` for delete, `☀️`/`🌙` for theme toggle
- **Consistent card design** — every item renders identically with bullet, text, timestamp, and delete button

### Principle 3: Error Prevention

> *"Even better than good error messages is a careful design which prevents a problem from occurring."*

- **Add button is disabled** when the input field is empty — users physically cannot add a blank entry
- **Whitespace trimming** — leading/trailing spaces are stripped before processing
- **Duplicate detection** — if a thought with the same text already exists, a warning toast appears and the item is not added
- The button state updates dynamically with every keystroke via the `_on_key_release` handler

### Principle 4: Recognition Rather Than Recall

> *"Minimize the user's memory load by making objects, actions, and options visible."*

- **Single-screen design** — all features are visible at once, no hidden menus or navigation
- **Placeholder text** in the input field: `"What's on your mind?"` — users immediately know what to type
- **Clear, descriptive labels** — `"＋ Add"`, `"Your Thoughts"`, `"MindFlow"` — no ambiguous icons without text
- **Contextual empty state** — when the journal is empty, an encouraging message with instructions is shown

### Principle 5: User Control & Freedom

> *"Users often choose system functions by mistake and need a clearly marked 'emergency exit'."*

- **Confirmation dialog before deletion** — clicking the delete button does not immediately remove the item; instead, a dialog asks the user to type `"yes"` to confirm
- **Cancel option** — dismissing the dialog or typing anything other than "yes" cancels the deletion with a `"Deletion cancelled"` toast
- **Dark mode is always reversible** — the toggle switch can be flipped back at any time

### Principle 6: Aesthetic & Minimalist Design

> *"Interfaces should not contain information which is irrelevant or rarely needed."*

- **Clean vertical layout** — no sidebar, no tabs, no unnecessary navigation
- **Generous whitespace** — 24px padding on the main container, consistent inner spacing
- **Curated color palette** — harmonious, non-distracting colors (not default system colors)
- **Only essential elements** — every visible element serves a purpose: header (branding + theme), input (add), list (view), status (feedback)
- **Rounded corners** (`corner_radius=12-16`) on all card elements for a modern, approachable feel

### Principle 7: Clear Feedback

> *"The system should provide appropriate feedback within reasonable time."*

- **Hover effects on item cards** — cards change background color on mouse hover, indicating interactivity
- **Hover effects on buttons** — delete and add buttons visually respond to mouse proximity
- **Toast notifications with contextual icons** — ✓ for success (green), ✕ for deletion (red), ⚠ for warnings (orange)
- **Auto-dismiss toasts** — notifications fade away after 2.2 seconds, keeping the interface clean
- **Input focus** — the entry field is automatically focused when the app launches

---

## 🏗️ Application Structure

```
mindflow.py (single file)
│
├── COLORS dict          — Light/Dark theme color palettes
├── ToastNotification    — Auto-dismissing overlay notification widget
├── ItemCard             — Individual thought card with hover effects
└── MindFlowApp          — Main application class
    ├── _build_header()        → App title, icon, dark mode toggle
    ├── _build_input_section() → Entry field + Add button
    ├── _build_items_section() → Scrollable card list + empty state
    ├── _build_status_bar()    → Live item counter
    ├── _add_item()            → Core add logic with validation
    ├── _delete_item()         → Delete with confirmation dialog
    ├── _toggle_dark_mode()    → Theme switching
    └── _show_toast()          → Notification system
```

---

## 🚀 How to Run

### 1. Install Python (if not already installed)
Ensure you have Python 3.8 or newer installed on your system.

### 2. Install Dependencies
MindFlow uses the `customtkinter` library for its modern user interface. You need to install it before running the app.

Open your terminal or command prompt and run:
```bash
pip install customtkinter
```
*(Note: On some Linux distributions, you may need to run `pip install --break-system-packages customtkinter` if you encounter a PEP 668 error).*

### 3. Run the Application
Navigate to the directory containing the file and run it:

**On Windows:**
```cmd
python mindflow.py
```

**On macOS/Linux:**
```bash
python3 mindflow.py
```

---

## 📦 Submission Contents

| Item | File | Status |
|---|---|---|
| Python Source Code | `mindflow.py` | ✅ Complete — runs without errors |
| Demo Video (1 min max) | *To be recorded* | 📹 Face + voice-over required |

---

## 📝 Notes for Demo Video

When recording the 1-minute video, demonstrate the following in order:

1. **Launch the app** — show the clean initial interface with the empty state message
2. **Add 2-3 thoughts** — type and press Enter or click Add; point out the toast notifications and the count updating
3. **Try an empty input** — show the Add button is disabled (Error Prevention)
4. **Try a duplicate** — show the warning toast (Error Prevention)
5. **Delete an item** — click ✕, show the confirmation dialog, confirm deletion
6. **Toggle Dark Mode** — switch to dark mode, then back to light
7. **Briefly name the HCI principles** — "This app demonstrates Visibility of System Status through toast notifications, Error Prevention through the disabled button, Consistency through uniform styling..." etc.
