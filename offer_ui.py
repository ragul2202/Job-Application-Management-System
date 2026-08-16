import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class OfferUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Offer Management")
        self.root.geometry("1200x700")

        self.selected_id = None
        self.application_map = {}

        self.create_ui()
        self.load_applications()
        self.load_offers()

    # =====================================================
    # CREATE UI
    # =====================================================

    def create_ui(self):

        title = tk.Label(
            self.root,
            text="OFFER MANAGEMENT",
            font=("Arial", 22, "bold")
        )

        title.pack(pady=15)

        # =================================================
        # FORM
        # =================================================

        form = tk.Frame(self.root)
        form.pack(pady=10)

        # Application

        tk.Label(
            form,
            text="Application"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=8
        )

        self.application_combo = ttk.Combobox(
            form,
            width=35,
            state="readonly"
        )

        self.application_combo.grid(
            row=0,
            column=1,
            padx=10
        )

        # Offered Salary

        tk.Label(
            form,
            text="Offered Salary"
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        self.salary_entry = tk.Entry(
            form,
            width=25
        )

        self.salary_entry.grid(
            row=0,
            column=3,
            padx=10
        )

        # Joining Date

        tk.Label(
            form,
            text="Joining Date"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=8
        )

        self.joining_date_entry = tk.Entry(
            form,
            width=25
        )

        self.joining_date_entry.grid(
            row=1,
            column=1,
            padx=10
        )

        # Offer Status

        tk.Label(
            form,
            text="Offer Status"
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
                "Pending",
                "Accepted",
                "Rejected",
                "Withdrawn"
            ]
        )

        self.status_combo.grid(
            row=1,
            column=3,
            padx=10
        )

        # Remarks

        tk.Label(
            form,
            text="Remarks"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=8
        )

        self.remarks_text = tk.Text(
            form,
            width=65,
            height=5
        )

        self.remarks_text.grid(
            row=2,
            column=1,
            columnspan=3,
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
            text="Add Offer",
            width=17,
            command=self.add_offer
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Update",
            width=17,
            command=self.update_offer
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Delete",
            width=17,
            command=self.delete_offer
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
            command=self.search_offers
        ).pack(
            side="left"
        )

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_offers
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
            "Salary",
            "Joining Date",
            "Status",
            "Remarks"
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
            "ID",
            width=70,
            anchor="center"
        )

        self.table.column(
            "Company",
            width=180,
            anchor="center"
        )

        self.table.column(
            "Job Role",
            width=180,
            anchor="center"
        )

        self.table.column(
            "Salary",
            width=120,
            anchor="center"
        )

        self.table.column(
            "Joining Date",
            width=130,
            anchor="center"
        )

        self.table.column(
            "Status",
            width=120,
            anchor="center"
        )

        self.table.column(
            "Remarks",
            width=300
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
            self.select_offer
        )

    # =====================================================
    # LOAD APPLICATIONS
    # =====================================================

    def load_applications(self):

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                a.application_id,
                c.company_name,
                a.job_role
            FROM applications a
            JOIN companies c
                ON a.company_id = c.company_id
            ORDER BY a.application_id DESC
        """

        try:

            cursor.execute(query)

            applications = cursor.fetchall()

            self.application_map.clear()

            values = []

            for application_id, company_name, job_role in applications:

                display = (
                    str(application_id)
                    + " - "
                    + company_name
                    + " - "
                    + job_role
                )

                self.application_map[
                    display
                ] = application_id

                values.append(display)

            self.application_combo["values"] = values

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # LOAD OFFERS
    # =====================================================

    def load_offers(self):

        for item in self.table.get_children():
            self.table.delete(item)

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
                o.joining_date,
                o.offer_status,
                o.remarks
            FROM offers o
            JOIN applications a
                ON o.application_id = a.application_id
            JOIN companies c
                ON a.company_id = c.company_id
            ORDER BY o.offer_id DESC
        """

        try:

            cursor.execute(query)

            offers = cursor.fetchall()

            for offer in offers:

                self.table.insert(
                    "",
                    "end",
                    values=offer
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
    # ADD OFFER
    # =====================================================

    def add_offer(self):

        application_display = (
            self.application_combo.get()
        )

        salary = (
            self.salary_entry.get().strip()
        )

        joining_date = (
            self.joining_date_entry
            .get()
            .strip()
        )

        status = (
            self.status_combo.get()
        )

        remarks = (
            self.remarks_text
            .get("1.0", tk.END)
            .strip()
        )

        if not application_display:

            messagebox.showwarning(
                "Warning",
                "Select an application."
            )

            return

        if not salary:

            messagebox.showwarning(
                "Warning",
                "Enter offered salary."
            )

            return

        try:

            salary = float(salary)

        except ValueError:

            messagebox.showwarning(
                "Warning",
                "Salary must be a number."
            )

            return

        application_id = self.application_map.get(
            application_display
        )

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            INSERT INTO offers
            (
                application_id,
                offered_salary,
                joining_date,
                offer_status,
                remarks
            )
            VALUES
            (%s, %s, %s, %s, %s)
        """

        try:

            cursor.execute(
                query,
                (
                    application_id,
                    salary,
                    joining_date or None,
                    status or "Pending",
                    remarks or None
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Offer added successfully!"
            )

            self.clear_form()
            self.load_offers()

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
    # SELECT OFFER
    # =====================================================

    def select_offer(self, event):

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

        application_id = (
            self.get_application_id(
                self.selected_id
            )
        )

        for display, value in self.application_map.items():

            if str(value) == str(application_id):

                self.application_combo.set(
                    display
                )

                break

        self.salary_entry.delete(
            0,
            tk.END
        )

        self.salary_entry.insert(
            0,
            values[3]
        )

        self.joining_date_entry.delete(
            0,
            tk.END
        )

        self.joining_date_entry.insert(
            0,
            values[4]
        )

        self.status_combo.set(
            values[5]
        )

        self.remarks_text.delete(
            "1.0",
            tk.END
        )

        self.remarks_text.insert(
            "1.0",
            values[6]
        )

    # =====================================================
    # GET APPLICATION ID
    # =====================================================

    def get_application_id(
        self,
        offer_id
    ):

        connection = get_connection()

        if connection is None:
            return None

        cursor = connection.cursor()

        query = """
            SELECT application_id
            FROM offers
            WHERE offer_id = %s
        """

        try:

            cursor.execute(
                query,
                (offer_id,)
            )

            result = cursor.fetchone()

            if result:
                return result[0]

        except Exception:

            return None

        finally:

            cursor.close()
            connection.close()

        return None

    # =====================================================
    # UPDATE OFFER
    # =====================================================

    def update_offer(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select an offer first."
            )

            return

        application_display = (
            self.application_combo.get()
        )

        application_id = self.application_map.get(
            application_display
        )

        salary = (
            self.salary_entry.get().strip()
        )

        joining_date = (
            self.joining_date_entry
            .get()
            .strip()
        )

        status = (
            self.status_combo.get()
        )

        remarks = (
            self.remarks_text
            .get("1.0", tk.END)
            .strip()
        )

        try:

            salary = float(salary)

        except ValueError:

            messagebox.showwarning(
                "Warning",
                "Salary must be a number."
            )

            return

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            UPDATE offers
            SET
                application_id = %s,
                offered_salary = %s,
                joining_date = %s,
                offer_status = %s,
                remarks = %s
            WHERE offer_id = %s
        """

        try:

            cursor.execute(
                query,
                (
                    application_id,
                    salary,
                    joining_date or None,
                    status or "Pending",
                    remarks or None,
                    self.selected_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Offer updated successfully!"
            )

            self.clear_form()
            self.load_offers()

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
    # DELETE OFFER
    # =====================================================

    def delete_offer(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select an offer first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this offer?"
        )

        if not confirm:
            return

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            DELETE FROM offers
            WHERE offer_id = %s
        """

        try:

            cursor.execute(
                query,
                (self.selected_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Offer deleted successfully!"
            )

            self.clear_form()
            self.load_offers()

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

    def search_offers(self):

        keyword = (
            self.search_entry
            .get()
            .strip()
        )

        for item in self.table.get_children():
            self.table.delete(item)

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
                o.joining_date,
                o.offer_status,
                o.remarks
            FROM offers o
            JOIN applications a
                ON o.application_id = a.application_id
            JOIN companies c
                ON a.company_id = c.company_id
            WHERE c.company_name LIKE %s
               OR a.job_role LIKE %s
               OR o.offer_status LIKE %s
               OR o.remarks LIKE %s
            ORDER BY o.offer_id DESC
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

            offers = cursor.fetchall()

            for offer in offers:

                self.table.insert(
                    "",
                    "end",
                    values=offer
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
    # CLEAR
    # =====================================================

    def clear_form(self):

        self.application_combo.set("")

        self.salary_entry.delete(
            0,
            tk.END
        )

        self.joining_date_entry.delete(
            0,
            tk.END
        )

        self.status_combo.set("")

        self.remarks_text.delete(
            "1.0",
            tk.END
        )

        self.selected_id = None


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = OfferUI(root)

    root.mainloop()