import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class Dashboard:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Job Application Management System"
        )

        self.root.geometry(
            "1250x750"
        )

        self.root.configure(
            bg="#f4f6f8"
        )

        self.create_dashboard()

        self.load_statistics()

        self.load_recent_applications()

        self.load_recent_offers()

    # =====================================================
    # MAIN DASHBOARD
    # =====================================================

    def create_dashboard(self):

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
            padx=30,
            pady=20
        )

        refresh_button = tk.Button(
            header,
            text="Refresh",
            font=("Arial", 10, "bold"),
            command=self.refresh_dashboard
        )

        refresh_button.pack(
            side="right",
            padx=30
        )

        # -------------------------------------------------
        # WELCOME
        # -------------------------------------------------

        welcome = tk.Label(
            self.root,
            text="Dashboard & Analytics",
            font=("Arial", 18, "bold"),
            bg="#f4f6f8",
            fg="#111827"
        )

        welcome.pack(
            anchor="w",
            padx=30,
            pady=(20, 10)
        )

        # -------------------------------------------------
        # STATISTICS
        # -------------------------------------------------

        stats_frame = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        stats_frame.pack(
            fill="x",
            padx=25
        )

        self.total_companies = self.create_stat_card(
            stats_frame,
            "Total Companies",
            "0",
            0
        )

        self.total_applications = self.create_stat_card(
            stats_frame,
            "Applications",
            "0",
            1
        )

        self.total_interviews = self.create_stat_card(
            stats_frame,
            "Interviews",
            "0",
            2
        )

        self.total_offers = self.create_stat_card(
            stats_frame,
            "Offers",
            "0",
            3
        )

        self.accepted_offers = self.create_stat_card(
            stats_frame,
            "Accepted Offers",
            "0",
            4
        )

        # -------------------------------------------------
        # SECOND ROW
        # -------------------------------------------------

        second_frame = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        second_frame.pack(
            fill="x",
            padx=25,
            pady=15
        )

        self.pending_applications = self.create_small_card(
            second_frame,
            "Pending Applications",
            "0",
            0
        )

        self.interview_passed = self.create_small_card(
            second_frame,
            "Passed Interviews",
            "0",
            1
        )

        self.rejected_offers = self.create_small_card(
            second_frame,
            "Rejected Offers",
            "0",
            2
        )

        self.average_salary = self.create_small_card(
            second_frame,
            "Average Offered Salary",
            "₹0",
            3
        )

        # -------------------------------------------------
        # CONTENT AREA
        # -------------------------------------------------

        content = tk.Frame(
            self.root,
            bg="#f4f6f8"
        )

        content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        # -------------------------------------------------
        # RECENT APPLICATIONS
        # -------------------------------------------------

        application_frame = tk.LabelFrame(
            content,
            text="Recent Applications",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        application_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(0, 10)
        )

        application_columns = (
            "ID",
            "Company",
            "Job Role",
            "Status"
        )

        self.application_table = ttk.Treeview(
            application_frame,
            columns=application_columns,
            show="headings"
        )

        for column in application_columns:

            self.application_table.heading(
                column,
                text=column
            )

        self.application_table.column(
            "ID",
            width=60,
            anchor="center"
        )

        self.application_table.column(
            "Company",
            width=150
        )

        self.application_table.column(
            "Job Role",
            width=160
        )

        self.application_table.column(
            "Status",
            width=100,
            anchor="center"
        )

        self.application_table.pack(
            fill="both",
            expand=True
        )

        # -------------------------------------------------
        # RECENT OFFERS
        # -------------------------------------------------

        offer_frame = tk.LabelFrame(
            content,
            text="Recent Offers",
            font=("Arial", 12, "bold"),
            bg="white",
            padx=10,
            pady=10
        )

        offer_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=(10, 0)
        )

        offer_columns = (
            "ID",
            "Company",
            "Job Role",
            "Salary",
            "Status"
        )

        self.offer_table = ttk.Treeview(
            offer_frame,
            columns=offer_columns,
            show="headings"
        )

        for column in offer_columns:

            self.offer_table.heading(
                column,
                text=column
            )

        self.offer_table.column(
            "ID",
            width=50,
            anchor="center"
        )

        self.offer_table.column(
            "Company",
            width=130
        )

        self.offer_table.column(
            "Job Role",
            width=140
        )

        self.offer_table.column(
            "Salary",
            width=100,
            anchor="center"
        )

        self.offer_table.column(
            "Status",
            width=100,
            anchor="center"
        )

        self.offer_table.pack(
            fill="both",
            expand=True
        )

    # =====================================================
    # STAT CARD
    # =====================================================

    def create_stat_card(
        self,
        parent,
        title,
        value,
        column
    ):

        card = tk.Frame(
            parent,
            bg="white",
            bd=1,
            relief="solid",
            width=210,
            height=100
        )

        card.grid(
            row=0,
            column=column,
            padx=7,
            sticky="nsew"
        )

        parent.grid_columnconfigure(
            column,
            weight=1
        )

        title_label = tk.Label(
            card,
            text=title,
            font=("Arial", 10),
            bg="white",
            fg="#6b7280"
        )

        title_label.pack(
            pady=(15, 5)
        )

        value_label = tk.Label(
            card,
            text=value,
            font=("Arial", 22, "bold"),
            bg="white",
            fg="#111827"
        )

        value_label.pack()

        return value_label

    # =====================================================
    # SMALL CARD
    # =====================================================

    def create_small_card(
        self,
        parent,
        title,
        value,
        column
    ):

        card = tk.Frame(
            parent,
            bg="white",
            bd=1,
            relief="solid",
            height=75
        )

        card.grid(
            row=0,
            column=column,
            padx=7,
            sticky="nsew"
        )

        parent.grid_columnconfigure(
            column,
            weight=1
        )

        title_label = tk.Label(
            card,
            text=title,
            font=("Arial", 9),
            bg="white",
            fg="#6b7280"
        )

        title_label.pack(
            pady=(10, 2)
        )

        value_label = tk.Label(
            card,
            text=value,
            font=("Arial", 16, "bold"),
            bg="white",
            fg="#2563eb"
        )

        value_label.pack()

        return value_label

    # =====================================================
    # LOAD STATISTICS
    # =====================================================

    def load_statistics(self):

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:

            # Companies

            cursor.execute(
                "SELECT COUNT(*) FROM companies"
            )

            companies = cursor.fetchone()[0]

            # Applications

            cursor.execute(
                "SELECT COUNT(*) FROM applications"
            )

            applications = cursor.fetchone()[0]

            # Interviews

            cursor.execute(
                "SELECT COUNT(*) FROM interviews"
            )

            interviews = cursor.fetchone()[0]

            # Offers

            cursor.execute(
                "SELECT COUNT(*) FROM offers"
            )

            offers = cursor.fetchone()[0]

            # Accepted offers

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM offers
                WHERE offer_status = 'Accepted'
                """
            )

            accepted = cursor.fetchone()[0]

            # Pending applications

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM applications
                WHERE status = 'Applied'
                """
            )

            pending = cursor.fetchone()[0]

            # Passed interviews

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM interviews
                WHERE result IN ('Passed', 'Selected')
                """
            )

            passed = cursor.fetchone()[0]

            # Rejected offers

            cursor.execute(
                """
                SELECT COUNT(*)
                FROM offers
                WHERE offer_status = 'Rejected'
                """
            )

            rejected = cursor.fetchone()[0]

            # Average salary

            cursor.execute(
                """
                SELECT COALESCE(
                    AVG(offered_salary),
                    0
                )
                FROM offers
                """
            )

            average_salary = cursor.fetchone()[0]

            # Update cards

            self.total_companies.config(
                text=str(companies)
            )

            self.total_applications.config(
                text=str(applications)
            )

            self.total_interviews.config(
                text=str(interviews)
            )

            self.total_offers.config(
                text=str(offers)
            )

            self.accepted_offers.config(
                text=str(accepted)
            )

            self.pending_applications.config(
                text=str(pending)
            )

            self.interview_passed.config(
                text=str(passed)
            )

            self.rejected_offers.config(
                text=str(rejected)
            )

            self.average_salary.config(
                text="₹"
                + format(
                    float(average_salary),
                    ",.0f"
                )
            )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # RECENT APPLICATIONS
    # =====================================================

    def load_recent_applications(self):

        for item in self.application_table.get_children():

            self.application_table.delete(
                item
            )

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                a.application_id,
                c.company_name,
                a.job_role,
                a.status
            FROM applications a
            JOIN companies c
                ON a.company_id = c.company_id
            ORDER BY a.application_id DESC
            LIMIT 10
        """

        try:

            cursor.execute(query)

            rows = cursor.fetchall()

            for row in rows:

                self.application_table.insert(
                    "",
                    "end",
                    values=row
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # RECENT OFFERS
    # =====================================================

    def load_recent_offers(self):

        for item in self.offer_table.get_children():

            self.offer_table.delete(
                item
            )

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                o.offer_id,
                c.company_name,
                a.job_role,
                o.offered_salary,
                o.offer_status
            FROM offers o
            JOIN applications a
                ON o.application_id = a.application_id
            JOIN companies c
                ON a.company_id = c.company_id
            ORDER BY o.offer_id DESC
            LIMIT 10
        """

        try:

            cursor.execute(query)

            rows = cursor.fetchall()

            for row in rows:

                self.offer_table.insert(
                    "",
                    "end",
                    values=row
                )

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # REFRESH
    # =====================================================

    def refresh_dashboard(self):

        self.load_statistics()

        self.load_recent_applications()

        self.load_recent_offers()


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = Dashboard(root)

    root.mainloop()