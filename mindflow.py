"""
MindFlow — Daily Mindfulness & Focus Journal
=============================================
CSM 357: Human-Computer Interaction — Final Term Project
Kwame Nkrumah University of Science and Technology

A beautifully designed single-screen Python GUI application that lets users
capture quick thoughts, tasks, and reflections throughout the day.

HCI Principles Demonstrated:
1. Visibility of System Status — Toast notifications, live item count
2. Consistency & Standards — Uniform styling, standard iconography
3. Error Prevention — Disabled add button on empty input, duplicate check
4. Recognition Rather Than Recall — Clear labels, placeholder text, single screen
5. User Control & Freedom — Confirmation before deletion, undo-friendly
6. Aesthetic & Minimalist Design — Clean layout, generous whitespace
7. Clear Feedback — Hover effects, toast messages, focus indicators

Framework: CustomTkinter (modern themed Tkinter wrapper)
Data Storage: In-memory Python list
"""

import customtkinter as ctk
from datetime import datetime
import threading


# ─────────────────────────────────────────────
# Color Palette
# ─────────────────────────────────────────────
COLORS = {
    "light": {
        "bg":           "#F5F5F7",
        "card_bg":      "#FFFFFF",
        "card_hover":   "#F0EDFF",
        "primary":      "#6C63FF",
        "primary_hover":"#5A52E0",
        "text":         "#1D1D1F",
        "text_secondary":"#86868B",
        "border":       "#E5E5EA",
        "success":      "#34C759",
        "danger":       "#FF3B30",
        "warning":      "#FF9500",
        "input_bg":     "#FFFFFF",
        "toast_bg":     "#1D1D1F",
        "toast_text":   "#FFFFFF",
        "header_bg":    "#FFFFFF",
        "scrollbar":    "#D1D1D6",
    },
    "dark": {
        "bg":           "#0D0D11",
        "card_bg":      "#1C1C1E",
        "card_hover":   "#2C2C34",
        "primary":      "#7B73FF",
        "primary_hover":"#9A94FF",
        "text":         "#F5F5F7",
        "text_secondary":"#8E8E93",
        "border":       "#38383A",
        "success":      "#30D158",
        "danger":       "#FF453A",
        "warning":      "#FFD60A",
        "input_bg":     "#1C1C1E",
        "toast_bg":     "#F5F5F7",
        "toast_text":   "#1D1D1F",
        "header_bg":    "#1C1C1E",
        "scrollbar":    "#48484A",
    }
}


class ToastNotification(ctk.CTkFrame):
    """
    Animated toast notification overlay.
    Appears at the bottom of the window, auto-dismisses after a set duration.
    Demonstrates: Visibility of System Status + Clear Feedback
    """

    def __init__(self, master, message, toast_type="success", duration=2200):
        super().__init__(master, corner_radius=12, height=48)

        self.master_widget = master
        self.duration = duration

        # Choose icon and color based on type
        icons = {"success": "✓", "danger": "✕", "warning": "⚠"}
        icon = icons.get(toast_type, "ℹ")

        mode = "dark" if ctk.get_appearance_mode() == "Dark" else "light"
        colors = COLORS[mode]

        self.configure(fg_color=colors["toast_bg"])

        # Content
        content_frame = ctk.CTkFrame(self, fg_color="transparent")
        content_frame.pack(padx=20, pady=12)

        icon_label = ctk.CTkLabel(
            content_frame,
            text=icon,
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color=colors.get(toast_type, colors["primary"]),
        )
        icon_label.pack(side="left", padx=(0, 10))

        msg_label = ctk.CTkLabel(
            content_frame,
            text=message,
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color=colors["toast_text"],
        )
        msg_label.pack(side="left")

        # Position at the bottom center
        self.place(relx=0.5, rely=0.95, anchor="center")
        self.lift()

        # Auto-dismiss
        self._dismiss_timer = self.after(self.duration, self.dismiss)

    def dismiss(self):
        """Remove the toast from the screen."""
        try:
            self.after_cancel(self._dismiss_timer)
        except (ValueError, AttributeError):
            pass
        self.destroy()


class ItemCard(ctk.CTkFrame):
    """
    Individual item card displaying the thought text, timestamp, and a delete button.
    Demonstrates: Recognition Rather Than Recall, Aesthetic Design
    """

    def __init__(self, master, text, timestamp, on_delete, colors):
        super().__init__(
            master,
            corner_radius=12,
            fg_color=colors["card_bg"],
            border_width=1,
            border_color=colors["border"],
            height=56,
        )
        self.pack_propagate(False)
        self.colors = colors
        self.on_delete = on_delete
        self.item_text = text

        # Hover effects — demonstrates Clear Feedback
        self.bind("<Enter>", self._on_hover_enter)
        self.bind("<Leave>", self._on_hover_leave)

        # Left section: bullet + text
        left_frame = ctk.CTkFrame(self, fg_color="transparent")
        left_frame.pack(side="left", fill="x", expand=True, padx=(16, 8), pady=10)

        bullet = ctk.CTkLabel(
            left_frame,
            text="●",
            font=ctk.CTkFont(size=8),
            text_color=colors["primary"],
            width=16,
        )
        bullet.pack(side="left", padx=(0, 10))

        text_label = ctk.CTkLabel(
            left_frame,
            text=text,
            font=ctk.CTkFont(family="Segoe UI", size=14),
            text_color=colors["text"],
            anchor="w",
        )
        text_label.pack(side="left", fill="x", expand=True)

        # Right section: timestamp + delete
        right_frame = ctk.CTkFrame(self, fg_color="transparent")
        right_frame.pack(side="right", padx=(8, 12), pady=10)

        time_label = ctk.CTkLabel(
            right_frame,
            text=timestamp,
            font=ctk.CTkFont(family="Segoe UI", size=11),
            text_color=colors["text_secondary"],
        )
        time_label.pack(side="left", padx=(0, 12))

        delete_btn = ctk.CTkButton(
            right_frame,
            text="✕",
            width=32,
            height=32,
            corner_radius=8,
            font=ctk.CTkFont(size=14, weight="bold"),
            fg_color="transparent",
            text_color=colors["text_secondary"],
            hover_color=colors["danger"],
            command=self._handle_delete,
        )
        delete_btn.pack(side="left")

        # Make child widgets also trigger hover
        for widget in [left_frame, bullet, text_label, right_frame, time_label]:
            widget.bind("<Enter>", self._on_hover_enter)
            widget.bind("<Leave>", self._on_hover_leave)

    def _on_hover_enter(self, event=None):
        self.configure(fg_color=self.colors["card_hover"])

    def _on_hover_leave(self, event=None):
        self.configure(fg_color=self.colors["card_bg"])

    def _handle_delete(self):
        self.on_delete(self.item_text)


class MindFlowApp(ctk.CTk):
    """
    MindFlow — Main Application Window
    A single-screen mindfulness journal application.
    """

    def __init__(self):
        super().__init__()

        # ── Window Configuration ──
        self.title("MindFlow — Focus Journal")
        self.geometry("520x700")
        self.minsize(460, 600)
        self.resizable(True, True)

        # ── State ──
        self.items = []           # In-memory storage (list of dicts)
        self.current_toast = None
        self._is_dark = False

        # ── Set Initial Appearance ──
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        # ── Build the UI ──
        self._build_ui()
        self._update_empty_state()

        # Focus the input on launch
        self.after(100, lambda: self.entry.focus_set())

    # ─────────────────────────────────────────────
    # UI Construction
    # ─────────────────────────────────────────────

    def _get_colors(self):
        """Get the current color palette based on the appearance mode."""
        return COLORS["dark"] if self._is_dark else COLORS["light"]

    def _build_ui(self):
        """Construct the entire single-screen interface."""
        colors = self._get_colors()

        self.configure(fg_color=colors["bg"])

        # ────── Main Container ──────
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=24, pady=(16, 20))

        # ────── 1. HEADER ──────
        self._build_header(colors)

        # ────── 2. INPUT SECTION ──────
        self._build_input_section(colors)

        # ────── 3. ITEMS LIST ──────
        self._build_items_section(colors)

        # ────── 4. STATUS BAR ──────
        self._build_status_bar(colors)

    def _build_header(self, colors):
        """
        Header with app title, tagline, and dark mode toggle.
        Demonstrates: Consistency & Standards, Aesthetic Design
        """
        header_frame = ctk.CTkFrame(
            self.main_container,
            fg_color=colors["header_bg"],
            corner_radius=16,
            border_width=1,
            border_color=colors["border"],
        )
        header_frame.pack(fill="x", pady=(0, 16))

        header_inner = ctk.CTkFrame(header_frame, fg_color="transparent")
        header_inner.pack(fill="x", padx=20, pady=16)

        # Title section
        title_frame = ctk.CTkFrame(header_inner, fg_color="transparent")
        title_frame.pack(side="left")

        # App icon
        icon_label = ctk.CTkLabel(
            title_frame,
            text="🧠",
            font=ctk.CTkFont(size=28),
        )
        icon_label.pack(side="left", padx=(0, 12))

        text_frame = ctk.CTkFrame(title_frame, fg_color="transparent")
        text_frame.pack(side="left")

        title_label = ctk.CTkLabel(
            text_frame,
            text="MindFlow",
            font=ctk.CTkFont(family="Segoe UI", size=24, weight="bold"),
            text_color=colors["primary"],
        )
        title_label.pack(anchor="w")

        subtitle_label = ctk.CTkLabel(
            text_frame,
            text="Capture your thoughts, one at a time.",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=colors["text_secondary"],
        )
        subtitle_label.pack(anchor="w")

        # Dark mode toggle — Mandatory Feature
        toggle_frame = ctk.CTkFrame(header_inner, fg_color="transparent")
        toggle_frame.pack(side="right")

        self.mode_label = ctk.CTkLabel(
            toggle_frame,
            text="☀️",
            font=ctk.CTkFont(size=18),
        )
        self.mode_label.pack(side="left", padx=(0, 8))

        self.dark_switch = ctk.CTkSwitch(
            toggle_frame,
            text="",
            width=48,
            height=24,
            switch_width=44,
            switch_height=22,
            command=self._toggle_dark_mode,
            progress_color=colors["primary"],
            button_color="#FFFFFF",
            fg_color=colors["border"],
        )
        self.dark_switch.pack(side="left")

    def _build_input_section(self, colors):
        """
        Input field with Add button.
        Demonstrates: Error Prevention, Recognition Rather Than Recall
        """
        input_frame = ctk.CTkFrame(
            self.main_container,
            fg_color=colors["card_bg"],
            corner_radius=14,
            border_width=1,
            border_color=colors["border"],
        )
        input_frame.pack(fill="x", pady=(0, 16))

        input_inner = ctk.CTkFrame(input_frame, fg_color="transparent")
        input_inner.pack(fill="x", padx=14, pady=14)

        # Entry field with placeholder — Recognition Rather Than Recall
        self.entry = ctk.CTkEntry(
            input_inner,
            placeholder_text="What's on your mind?",
            height=44,
            corner_radius=10,
            font=ctk.CTkFont(family="Segoe UI", size=14),
            fg_color=colors["input_bg"],
            text_color=colors["text"],
            placeholder_text_color=colors["text_secondary"],
            border_width=1,
            border_color=colors["border"],
        )
        self.entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        self.entry.bind("<Return>", self._on_enter_key)
        self.entry.bind("<KeyRelease>", self._on_key_release)

        # Add button — disabled by default (Error Prevention)
        self.add_btn = ctk.CTkButton(
            input_inner,
            text="＋ Add",
            width=90,
            height=44,
            corner_radius=10,
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            fg_color=colors["primary"],
            hover_color=colors["primary_hover"],
            text_color="#FFFFFF",
            command=self._add_item,
            state="disabled",
        )
        self.add_btn.pack(side="right")

    def _build_items_section(self, colors):
        """
        Scrollable area holding item cards.
        Demonstrates: Aesthetic & Minimalist Design
        """
        # Section header
        section_header = ctk.CTkFrame(self.main_container, fg_color="transparent")
        section_header.pack(fill="x", pady=(0, 8))

        list_title = ctk.CTkLabel(
            section_header,
            text="Your Thoughts",
            font=ctk.CTkFont(family="Segoe UI", size=14, weight="bold"),
            text_color=colors["text"],
        )
        list_title.pack(side="left")

        self.count_badge = ctk.CTkLabel(
            section_header,
            text="0",
            font=ctk.CTkFont(family="Segoe UI", size=12, weight="bold"),
            text_color="#FFFFFF",
            fg_color=colors["primary"],
            corner_radius=10,
            width=28,
            height=22,
        )
        self.count_badge.pack(side="left", padx=(8, 0))

        # Scrollable frame for items
        self.scroll_frame = ctk.CTkScrollableFrame(
            self.main_container,
            fg_color="transparent",
            corner_radius=0,
            scrollbar_button_color=colors["scrollbar"],
            scrollbar_button_hover_color=colors["primary"],
        )
        self.scroll_frame.pack(fill="both", expand=True, pady=(0, 12))

        # Empty state message
        self.empty_frame = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")

        empty_icon = ctk.CTkLabel(
            self.empty_frame,
            text="✨",
            font=ctk.CTkFont(size=40),
        )
        empty_icon.pack(pady=(40, 12))

        empty_title = ctk.CTkLabel(
            self.empty_frame,
            text="Your journal is empty",
            font=ctk.CTkFont(family="Segoe UI", size=16, weight="bold"),
            text_color=colors["text_secondary"],
        )
        empty_title.pack(pady=(0, 6))

        empty_subtitle = ctk.CTkLabel(
            self.empty_frame,
            text="Start by typing a thought above\nand pressing Enter or clicking Add.",
            font=ctk.CTkFont(family="Segoe UI", size=13),
            text_color=colors["text_secondary"],
            justify="center",
        )
        empty_subtitle.pack()

    def _build_status_bar(self, colors):
        """
        Bottom status bar showing item count.
        Demonstrates: Visibility of System Status
        """
        status_frame = ctk.CTkFrame(
            self.main_container,
            fg_color=colors["card_bg"],
            corner_radius=10,
            border_width=1,
            border_color=colors["border"],
            height=40,
        )
        status_frame.pack(fill="x")
        status_frame.pack_propagate(False)

        self.status_label = ctk.CTkLabel(
            status_frame,
            text="✨ Your journal is empty — start capturing thoughts!",
            font=ctk.CTkFont(family="Segoe UI", size=12),
            text_color=colors["text_secondary"],
        )
        self.status_label.pack(expand=True)

    # ─────────────────────────────────────────────
    # Core Functionality
    # ─────────────────────────────────────────────

    def _add_item(self):
        """Add a new thought to the journal."""
        raw_text = self.entry.get()
        text = raw_text.strip()

        # Error Prevention — empty input
        if not text:
            self._show_toast("Please type something first.", "warning")
            return

        # Error Prevention — duplicate check
        existing_texts = [item["text"].lower() for item in self.items]
        if text.lower() in existing_texts:
            self._show_toast("This thought is already noted!", "warning")
            self.entry.delete(0, "end")
            return

        # Add to in-memory storage
        timestamp = datetime.now().strftime("%I:%M %p")
        item_data = {"text": text, "timestamp": timestamp}
        self.items.append(item_data)

        # Update UI
        self._render_items()
        self._update_status()

        # Clear input and refocus
        self.entry.delete(0, "end")
        self.add_btn.configure(state="disabled")
        self.entry.focus_set()

        # Feedback — toast notification
        self._show_toast("Thought captured!", "success")

    def _delete_item(self, text):
        """
        Delete an item after confirmation.
        Demonstrates: User Control & Freedom
        """
        # Confirmation dialog — User Control & Freedom
        dialog = ctk.CTkInputDialog(
            text=f"Type 'yes' to remove:\n\"{text[:40]}{'...' if len(text) > 40 else ''}\"",
            title="Confirm Deletion",
        )
        response = dialog.get_input()

        if response and response.strip().lower() == "yes":
            self.items = [item for item in self.items if item["text"] != text]
            self._render_items()
            self._update_status()
            self._show_toast("Entry removed.", "danger")
        else:
            self._show_toast("Deletion cancelled.", "warning")

    def _render_items(self):
        """Re-render all item cards in the scrollable frame."""
        # Clear existing cards
        for widget in self.scroll_frame.winfo_children():
            if widget != self.empty_frame:
                widget.destroy()

        colors = self._get_colors()

        # Render items in reverse chronological order (newest first)
        for item_data in reversed(self.items):
            card = ItemCard(
                master=self.scroll_frame,
                text=item_data["text"],
                timestamp=item_data["timestamp"],
                on_delete=self._delete_item,
                colors=colors,
            )
            card.pack(fill="x", pady=(0, 8))

        self._update_empty_state()

    def _update_empty_state(self):
        """Show or hide the empty state message."""
        if len(self.items) == 0:
            self.empty_frame.pack(fill="both", expand=True)
        else:
            self.empty_frame.pack_forget()

    def _update_status(self):
        """Update the status bar and count badge."""
        count = len(self.items)
        self.count_badge.configure(text=str(count))

        if count == 0:
            self.status_label.configure(
                text="✨ Your journal is empty — start capturing thoughts!"
            )
        elif count == 1:
            self.status_label.configure(text="🧠 1 thought captured")
        else:
            self.status_label.configure(text=f"🧠 {count} thoughts captured")

    # ─────────────────────────────────────────────
    # Event Handlers
    # ─────────────────────────────────────────────

    def _on_enter_key(self, event=None):
        """Handle Enter key press in the entry field."""
        if self.entry.get().strip():
            self._add_item()

    def _on_key_release(self, event=None):
        """
        Enable/disable Add button based on input content.
        Demonstrates: Error Prevention
        """
        text = self.entry.get().strip()
        if text:
            self.add_btn.configure(state="normal")
        else:
            self.add_btn.configure(state="disabled")

    # ─────────────────────────────────────────────
    # Dark Mode Toggle
    # ─────────────────────────────────────────────

    def _toggle_dark_mode(self):
        """
        Switch between Light and Dark mode.
        Demonstrates: Mandatory Feature + Usability/Accessibility
        """
        self._is_dark = not self._is_dark

        if self._is_dark:
            ctk.set_appearance_mode("dark")
            self.mode_label.configure(text="🌙")
        else:
            ctk.set_appearance_mode("light")
            self.mode_label.configure(text="☀️")

        # Rebuild the entire UI with new colors
        self._rebuild_ui()

    def _rebuild_ui(self):
        """Destroy and rebuild the UI to apply the new theme colors."""
        # Store current items
        saved_items = self.items.copy()

        # Destroy old UI
        self.main_container.destroy()

        # Rebuild
        self._build_ui()

        # Restore items
        self.items = saved_items
        self._render_items()
        self._update_status()

        # Restore toggle state
        if self._is_dark:
            self.dark_switch.select()
            self.mode_label.configure(text="🌙")

    # ─────────────────────────────────────────────
    # Toast Notification System
    # ─────────────────────────────────────────────

    def _show_toast(self, message, toast_type="success"):
        """
        Display a temporary toast notification.
        Demonstrates: Visibility of System Status, Clear Feedback
        """
        # Dismiss any existing toast
        if self.current_toast is not None:
            try:
                self.current_toast.dismiss()
            except Exception:
                pass

        self.current_toast = ToastNotification(
            self, message, toast_type=toast_type, duration=2200
        )


# ─────────────────────────────────────────────
# Application Entry Point
# ─────────────────────────────────────────────

if __name__ == "__main__":
    app = MindFlowApp()
    app.mainloop()
