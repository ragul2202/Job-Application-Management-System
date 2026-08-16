import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os


class MainUI:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Job Application Management System"
        )

        self.root.geometry(
            "1200x750"
        )

        self.root.configure(
            bg="#f4f6f8"
        )

        self.create_ui()

    # =====================================================
    # MAIN UI
    # =====================================================

    def create_ui(self):

        # -------------------------------------------------
        # HEADER
        # -------------------------------------------------

        header = tk.Frame(
            self.root,
            bg="#1f2937",
            height=80
        )

        header.pack(
            fill="x"
        )

        title = tk.Label(
            header,
            text="JOB APPLICATION MANAGEMENT SYSTEM",
            font=("Arial", 22, "bold"),
            fg="white",
            bg="#1f2937"
        )

        title.pack(
            side="left",
            padx=25,
            pady=20
        )

        # -------------------------------------------------
        # SIDEBAR
        # -------------------------------------------------

        sidebar = tk.Frame(
            self.root,
            bg="#111827",
            width=230
        )

        sidebar.pack(
            side="left",
            fill="y"
        )

        sidebar.pack_propagate(
            False
        )

        menu_title = tk.Label(
            sidebar,
            text="MENU",
            font=("Arial", 12, "bold"),
            fg="#9ca3af",
            bg="#111827"
        )

        menu_title.pack(
            pady=(25, 15)
        )

        # -------------------------------------------------
        # MENU BUTTONS
        # -------------------------------------------------

        self.create_menu_button(
            sidebar,
            "Dashboard",
            "dashboard.py"
        )

        self.create_menu_button(
            sidebar,
            "Companies",
            "company_ui.py"
        )

        self.create_menu_button(
            sidebar,
            "Applications",
            "application_ui.py"
        )

        self.create_menu_button(
            sidebar,
            "Interviews",
            "interview_ui.py"
        )

        self.create_menu_button(
            sidebar,
            "Interview Questions",
            "question_ui.py"
        )

        self.create_menu_button(
            sidebar,
            "Offers",
            "offer_ui.py"
        )

        # -------------------------------------------------
        # EXIT BUTTON
        # -------------------------------------------------

        exit_button = tk.Button(
            sidebar,
            text="Exit",
            font=("Arial", 11, "bold"),
            fg="white",
            bg="#dc2626",
            activebackground="#b91c1c",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=self.exit_application
        )

        exit_button.pack(
            fill="x",
            padx=20,
            pady=(40, 10),
            ipady=8
        )

        # -------------------------------------------------
        # MAIN CONTENT
        # -------------------------------------------------

        content = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        content.pack(
            side="left",
            fill="both",
            expand=True
        )

        welcome = tk.Label(
            content,
            text="Welcome to Job Application Management System",
            font=("Arial", 20, "bold"),
            bg="#f4f6f8",
            fg="#111827"
        )

        welcome.pack(
            pady=(120, 15)
        )

        description = tk.Label(
            content,
            text=(
                "Manage companies, job applications, "
                "interviews, questions and offers\n"
                "from one centralized application."
            ),
            font=("Arial", 12),
            bg="#f4f6f8",
            fg="#6b7280",
            justify="center"
        )

        description.pack(
            pady=10
        )

        dashboard_button = tk.Button(
            content,
            text="Open Dashboard",
            font=("Arial", 12, "bold"),
            bg="#2563eb",
            fg="white",
            activebackground="#1d4ed8",
            activeforeground="white",
            relief="flat",
            cursor="hand2",
            command=lambda:
                self.open_module("dashboard.py")
        )

        dashboard_button.pack(
            pady=25,
            ipadx=25,
            ipady=10
        )

    # =====================================================
    # CREATE MENU BUTTON
    # =====================================================

    def create_menu_button(
        self,
        parent,
        text,
        file_name
    ):

        button = tk.Button(
            parent,
            text=text,
            font=("Arial", 11),
            fg="white",
            bg="#111827",
            activebackground="#374151",
            activeforeground="white",
            relief="flat",
            anchor="w",
            cursor="hand2",
            command=lambda:
                self.open_module(file_name)
        )

        button.pack(
            fill="x",
            padx=10,
            pady=3,
            ipady=8
        )

    # =====================================================
    # OPEN MODULE
    # =====================================================

    def open_module(
        self,
        file_name
    ):

        file_path = os.path.join(
            os.path.dirname(
                os.path.abspath(__file__)
            ),
            file_name
        )

        if not os.path.exists(file_path):

            messagebox.showerror(
                "File Not Found",
                f"{file_name} was not found."
            )

            return

        try:

            subprocess.Popen(
                [
                    sys.executable,
                    file_path
                ]
            )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

    # =====================================================
    # EXIT
    # =====================================================

    def exit_application(self):

        confirm = messagebox.askyesno(
            "Exit",
            "Are you sure you want to exit?"
        )

        if confirm:

            self.root.destroy()


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = MainUI(root)

    root.mainloop()