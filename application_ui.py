import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class ApplicationUI:

    def __init__(self, root):

        self.root = root

        self.root.title(
            "Job Application Management"
        )

        self.root.geometry(
            "1200x700"
        )

        self.selected_id = None
        self.company_map = {}

        self.create_ui()
        self.load_companies()
        self.load_applications()

    # =====================================================
    # CREATE UI
    # =====================================================

    def create_ui(self):

        title = tk.Label(
            self.root,
            text="JOB APPLICATION MANAGEMENT",
            font=("Arial", 22, "bold")
        )

        title.pack(pady=15)

        # =================================================
        # FORM
        # =================================================

        form = tk.Frame(self.root)

        form.pack(pady=10)

        # Company

        tk.Label(
            form,
            text="Company"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=8
        )

        self.company_combo = ttk.Combobox(
            form,
            width=23,
            state="readonly"
        )

        self.company_combo.grid(
            row=0,
            column=1,
            padx=10
        )

        # Job Role

        tk.Label(
            form,
            text="Job Role"
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        self.role_entry = tk.Entry(
            form,
            width=25
        )

        self.role_entry.grid(
            row=0,
            column=3,
            padx=10
        )

        # Application Date

        tk.Label(
            form,
            text="Application Date"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=8
        )

        self.date_entry = tk.Entry(
            form,
            width=25
        )

        self.date_entry.grid(
            row=1,
            column=1,
            padx=10
        )

        # Status

        tk.Label(
            form,
            text="Status"
        ).grid(
            row=1,
            column=2,
            padx=10
        )

        self.status_combo = ttk.Combobox(
            form,
            width=23,
            state="readonly",
            values=[
                "Applied",
                "Shortlisted",
                "Interview",
                "Selected",
                "Rejected",
                "Withdrawn"
            ]
        )

        self.status_combo.grid(
            row=1,
            column=3,
            padx=10
        )

        # Job Type

        tk.Label(
            form,
            text="Job Type"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=8
        )

        self.job_type_combo = ttk.Combobox(
            form,
            width=23,
            state="readonly",
            values=[
                "Full Time",
                "Part Time",
                "Internship",
                "Contract"
            ]
        )

        self.job_type_combo.grid(
            row=2,
            column=1,
            padx=10
        )

        # Salary Min

        tk.Label(
            form,
            text="Minimum Salary"
        ).grid(
            row=2,
            column=2,
            padx=10
        )

        self.min_salary_entry = tk.Entry(
            form,
            width=25
        )

        self.min_salary_entry.grid(
            row=2,
            column=3,
            padx=10
        )

        # Salary Max

        tk.Label(
            form,
            text="Maximum Salary"
        ).grid(
            row=3,
            column=0,
            padx=10,
            pady=8
        )

        self.max_salary_entry = tk.Entry(
            form,
            width=25
        )

        self.max_salary_entry.grid(
            row=3,
            column=1,
            padx=10
        )

        # Notes

        tk.Label(
            form,
            text="Notes"
        ).grid(
            row=3,
            column=2,
            padx=10
        )

        self.notes_entry = tk.Entry(
            form,
            width=25
        )

        self.notes_entry.grid(
            row=3,
            column=3,
            padx=10
        )

        # =================================================
        # BUTTONS
        # =================================================

        button_frame = tk.Frame(
            self.root
        )

        button_frame.pack(
            pady=15
        )

        tk.Button(
            button_frame,
            text="Add Application",
            width=17,
            command=self.add_application
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Update",
            width=17,
            command=self.update_application
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Delete",
            width=17,
            command=self.delete_application
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Clear",
            width=17,
            command=self.clear_form
        ).pack(
            side="left",
            padx=5
        )

        # =================================================
        # SEARCH
        # =================================================

        search_frame = tk.Frame(
            self.root
        )

        search_frame.pack(
            pady=10
        )

        tk.Label(
            search_frame,
            text="Search:"
        ).pack(
            side="left"
        )

        self.search_entry = tk.Entry(
            search_frame,
            width=35
        )

        self.search_entry.pack(
            side="left",
            padx=10
        )

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_applications
        ).pack(
            side="left"
        )

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_applications
        ).pack(
            side="left",
            padx=5
        )

        # =================================================
        # TABLE
        # =================================================

        table_frame = tk.Frame(
            self.root
        )

        table_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=15
        )

        columns = (
            "ID",
            "Company",
            "Job Role",
            "Date",
            "Status",
            "Job Type",
            "Min Salary",
            "Max Salary",
            "Notes"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            self.table.heading(
                column,
                text=column
            )

            self.table.column(
                column,
                width=120,
                anchor="center"
            )

        scrollbar_y = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        scrollbar_x = ttk.Scrollbar(
            table_frame,
            orient="horizontal",
            command=self.table.xview
        )

        self.table.configure(
            yscrollcommand=scrollbar_y.set,
            xscrollcommand=scrollbar_x.set
        )

        self.table.pack(
            side="top",
            fill="both",
            expand=True
        )

        scrollbar_y.pack(
            side="right",
            fill="y"
        )

        scrollbar_x.pack(
            side="bottom",
            fill="x"
        )

        self.table.bind(
            "<ButtonRelease-1>",
            self.select_application
        )

    # =====================================================
    # LOAD COMPANIES
    # =====================================================

    def load_companies(self):

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                company_id,
                company_name
            FROM companies
            ORDER BY company_name
        """

        try:

            cursor.execute(query)

            companies = cursor.fetchall()

            self.company_map.clear()

            company_names = []

            for company_id, company_name in companies:

                self.company_map[company_name] = company_id

                company_names.append(
                    company_name
                )

            self.company_combo["values"] = company_names

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # LOAD APPLICATIONS
    # =====================================================

    def load_applications(self):

        for item in self.table.get_children():

            self.table.delete(item)

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                a.application_id,
                c.company_name,
                a.job_role,
                a.application_date,
                a.status,
                a.job_type,
                a.salary_min,
                a.salary_max,
                a.notes
            FROM applications a
            JOIN companies c
                ON a.company_id = c.company_id
            ORDER BY a.application_id DESC
        """

        try:

            cursor.execute(query)

            applications = cursor.fetchall()

            for application in applications:

                self.table.insert(
                    "",
                    "end",
                    values=application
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
    # ADD APPLICATION
    # =====================================================

    def add_application(self):

        company_name = self.company_combo.get()
        job_role = self.role_entry.get().strip()
        application_date = self.date_entry.get().strip()
        status = self.status_combo.get()
        job_type = self.job_type_combo.get()
        min_salary = self.min_salary_entry.get().strip()
        max_salary = self.max_salary_entry.get().strip()
        notes = self.notes_entry.get().strip()

        if not company_name:

            messagebox.showwarning(
                "Warning",
                "Select a company."
            )

            return

        if not job_role:

            messagebox.showwarning(
                "Warning",
                "Enter job role."
            )

            return

        if not application_date:

            messagebox.showwarning(
                "Warning",
                "Enter application date."
            )

            return

        company_id = self.company_map.get(
            company_name
        )

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            INSERT INTO applications
            (
                company_id,
                job_role,
                application_date,
                status,
                job_type,
                salary_min,
                salary_max,
                notes
            )
            VALUES
            (%s, %s, %s, %s, %s, %s, %s, %s)
        """

        try:

            cursor.execute(
                query,
                (
                    company_id,
                    job_role,
                    application_date,
                    status,
                    job_type,
                    min_salary or None,
                    max_salary or None,
                    notes
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Application added successfully!"
            )

            self.clear_form()
            self.load_applications()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # SELECT APPLICATION
    # =====================================================

    def select_application(self, event):

        selected = self.table.focus()

        if not selected:
            return

        values = self.table.item(
            selected,
            "values"
        )

        if not values:
            return

        self.selected_id = values[0]

        self.company_combo.set(
            values[1]
        )

        self.role_entry.delete(
            0,
            tk.END
        )

        self.role_entry.insert(
            0,
            values[2]
        )

        self.date_entry.delete(
            0,
            tk.END
        )

        self.date_entry.insert(
            0,
            values[3]
        )

        self.status_combo.set(
            values[4]
        )

        self.job_type_combo.set(
            values[5]
        )

        self.min_salary_entry.delete(
            0,
            tk.END
        )

        self.min_salary_entry.insert(
            0,
            values[6]
        )

        self.max_salary_entry.delete(
            0,
            tk.END
        )

        self.max_salary_entry.insert(
            0,
            values[7]
        )

        self.notes_entry.delete(
            0,
            tk.END
        )

        self.notes_entry.insert(
            0,
            values[8]
        )

    # =====================================================
    # UPDATE APPLICATION
    # =====================================================

    def update_application(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select an application first."
            )

            return

        company_name = self.company_combo.get()

        company_id = self.company_map.get(
            company_name
        )

        job_role = self.role_entry.get().strip()
        application_date = self.date_entry.get().strip()
        status = self.status_combo.get()
        job_type = self.job_type_combo.get()
        min_salary = self.min_salary_entry.get().strip()
        max_salary = self.max_salary_entry.get().strip()
        notes = self.notes_entry.get().strip()

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            UPDATE applications
            SET
                company_id = %s,
                job_role = %s,
                application_date = %s,
                status = %s,
                job_type = %s,
                salary_min = %s,
                salary_max = %s,
                notes = %s
            WHERE application_id = %s
        """

        try:

            cursor.execute(
                query,
                (
                    company_id,
                    job_role,
                    application_date,
                    status,
                    job_type,
                    min_salary or None,
                    max_salary or None,
                    notes,
                    self.selected_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Application updated successfully!"
            )

            self.clear_form()
            self.load_applications()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # DELETE APPLICATION
    # =====================================================

    def delete_application(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select an application first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this application?"
        )

        if not confirm:
            return

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            DELETE FROM applications
            WHERE application_id = %s
        """

        try:

            cursor.execute(
                query,
                (self.selected_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Application deleted successfully!"
            )

            self.clear_form()
            self.load_applications()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # SEARCH
    # =====================================================

    def search_applications(self):

        keyword = self.search_entry.get().strip()

        for item in self.table.get_children():

            self.table.delete(item)

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                a.application_id,
                c.company_name,
                a.job_role,
                a.application_date,
                a.status,
                a.job_type,
                a.salary_min,
                a.salary_max,
                a.notes
            FROM applications a
            JOIN companies c
                ON a.company_id = c.company_id
            WHERE c.company_name LIKE %s
               OR a.job_role LIKE %s
               OR a.status LIKE %s
               OR a.job_type LIKE %s
            ORDER BY a.application_id DESC
        """

        value = "%" + keyword + "%"

        try:

            cursor.execute(
                query,
                (
                    value,
                    value,
                    value,
                    value
                )
            )

            applications = cursor.fetchall()

            for application in applications:

                self.table.insert(
                    "",
                    "end",
                    values=application
                )

        except Exception as error:

            messagebox.showerror(
                "Search Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # CLEAR FORM
    # =====================================================

    def clear_form(self):

        self.company_combo.set("")

        self.role_entry.delete(
            0,
            tk.END
        )

        self.date_entry.delete(
            0,
            tk.END
        )

        self.status_combo.set("")

        self.job_type_combo.set("")

        self.min_salary_entry.delete(
            0,
            tk.END
        )

        self.max_salary_entry.delete(
            0,
            tk.END
        )

        self.notes_entry.delete(
            0,
            tk.END
        )

        self.selected_id = None


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = ApplicationUI(root)

    root.mainloop()