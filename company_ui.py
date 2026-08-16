import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class CompanyUI:

    def __init__(self, root):
        self.root = root

        self.root.title("Company Management")
        self.root.geometry("1100x650")

        self.selected_id = None

        self.create_ui()
        self.load_companies()

    # =========================
    # CREATE UI
    # =========================

    def create_ui(self):

        title = tk.Label(
            self.root,
            text="COMPANY MANAGEMENT",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        # ---------- FORM ----------

        form = tk.Frame(self.root)
        form.pack(pady=10)

        tk.Label(
            form,
            text="Company Name"
        ).grid(row=0, column=0, padx=10, pady=8)

        self.name_entry = tk.Entry(
            form,
            width=25
        )
        self.name_entry.grid(
            row=0,
            column=1,
            padx=10
        )

        tk.Label(
            form,
            text="Industry"
        ).grid(row=0, column=2, padx=10)

        self.industry_entry = tk.Entry(
            form,
            width=25
        )
        self.industry_entry.grid(
            row=0,
            column=3,
            padx=10
        )

        tk.Label(
            form,
            text="Location"
        ).grid(row=1, column=0, padx=10, pady=8)

        self.location_entry = tk.Entry(
            form,
            width=25
        )
        self.location_entry.grid(
            row=1,
            column=1,
            padx=10
        )

        tk.Label(
            form,
            text="Website"
        ).grid(row=1, column=2, padx=10)

        self.website_entry = tk.Entry(
            form,
            width=25
        )
        self.website_entry.grid(
            row=1,
            column=3,
            padx=10
        )

        # ---------- BUTTONS ----------

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=15)

        tk.Button(
            button_frame,
            text="Add Company",
            command=self.add_company,
            width=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Update",
            command=self.update_company,
            width=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Delete",
            command=self.delete_company,
            width=15
        ).pack(side="left", padx=5)

        tk.Button(
            button_frame,
            text="Clear",
            command=self.clear_form,
            width=15
        ).pack(side="left", padx=5)

        # ---------- SEARCH ----------

        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=10)

        tk.Label(
            search_frame,
            text="Search:"
        ).pack(side="left")

        self.search_entry = tk.Entry(
            search_frame,
            width=30
        )
        self.search_entry.pack(
            side="left",
            padx=10
        )

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_company
        ).pack(side="left")

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_companies
        ).pack(
            side="left",
            padx=5
        )

        # ---------- TABLE ----------

        table_frame = tk.Frame(self.root)
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=15
        )

        columns = (
            "ID",
            "Company Name",
            "Industry",
            "Location",
            "Website"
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
                width=180,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        self.table.bind(
            "<ButtonRelease-1>",
            self.select_company
        )

    # =========================
    # LOAD COMPANIES
    # =========================

    def load_companies(self):

        for item in self.table.get_children():
            self.table.delete(item)

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                company_id,
                company_name,
                industry,
                location,
                website
            FROM companies
            ORDER BY company_id
        """

        try:

            cursor.execute(query)

            companies = cursor.fetchall()

            for company in companies:

                self.table.insert(
                    "",
                    "end",
                    values=company
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =========================
    # ADD COMPANY
    # =========================

    def add_company(self):

        name = self.name_entry.get().strip()
        industry = self.industry_entry.get().strip()
        location = self.location_entry.get().strip()
        website = self.website_entry.get().strip()

        if not name:

            messagebox.showwarning(
                "Warning",
                "Company name is required."
            )

            return

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:

            query = """
                INSERT INTO companies
                (
                    company_name,
                    industry,
                    location,
                    website
                )
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (
                    name,
                    industry,
                    location,
                    website
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Company added successfully!"
            )

            self.clear_form()
            self.load_companies()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =========================
    # SELECT COMPANY
    # =========================

    def select_company(self, event):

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

        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, values[1])

        self.industry_entry.delete(0, tk.END)
        self.industry_entry.insert(0, values[2])

        self.location_entry.delete(0, tk.END)
        self.location_entry.insert(0, values[3])

        self.website_entry.delete(0, tk.END)
        self.website_entry.insert(0, values[4])

    # =========================
    # UPDATE COMPANY
    # =========================

    def update_company(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select a company first."
            )

            return

        name = self.name_entry.get().strip()
        industry = self.industry_entry.get().strip()
        location = self.location_entry.get().strip()
        website = self.website_entry.get().strip()

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:

            query = """
                UPDATE companies
                SET
                    company_name = %s,
                    industry = %s,
                    location = %s,
                    website = %s
                WHERE company_id = %s
            """

            cursor.execute(
                query,
                (
                    name,
                    industry,
                    location,
                    website,
                    self.selected_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Company updated successfully!"
            )

            self.clear_form()
            self.load_companies()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =========================
    # DELETE COMPANY
    # =========================

    def delete_company(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select a company first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm",
            "Are you sure you want to delete this company?"
        )

        if not confirm:
            return

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:

            query = """
                DELETE FROM companies
                WHERE company_id = %s
            """

            cursor.execute(
                query,
                (self.selected_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Company deleted successfully!"
            )

            self.clear_form()
            self.load_companies()

        except Exception as error:

            connection.rollback()

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =========================
    # SEARCH COMPANY
    # =========================

    def search_company(self):

        keyword = self.search_entry.get().strip()

        for item in self.table.get_children():
            self.table.delete(item)

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                company_id,
                company_name,
                industry,
                location,
                website
            FROM companies
            WHERE company_name LIKE %s
               OR industry LIKE %s
               OR location LIKE %s
        """

        value = "%" + keyword + "%"

        try:

            cursor.execute(
                query,
                (
                    value,
                    value,
                    value
                )
            )

            companies = cursor.fetchall()

            for company in companies:

                self.table.insert(
                    "",
                    "end",
                    values=company
                )

        except Exception as error:

            messagebox.showerror(
                "Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =========================
    # CLEAR
    # =========================

    def clear_form(self):

        self.name_entry.delete(
            0,
            tk.END
        )

        self.industry_entry.delete(
            0,
            tk.END
        )

        self.location_entry.delete(
            0,
            tk.END
        )

        self.website_entry.delete(
            0,
            tk.END
        )

        self.selected_id = None


# =========================================================
# RUN COMPANY UI
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = CompanyUI(root)

    root.mainloop()