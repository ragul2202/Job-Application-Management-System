import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class InterviewUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Interview Management")
        self.root.geometry("1200x700")

        self.selected_id = None
        self.application_map = {}

        self.create_ui()
        self.load_applications()
        self.load_interviews()

    # =====================================================
    # CREATE UI
    # =====================================================

    def create_ui(self):

        title = tk.Label(
            self.root,
            text="INTERVIEW MANAGEMENT",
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

        # Round Name

        tk.Label(
            form,
            text="Round Name"
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        self.round_combo = ttk.Combobox(
            form,
            width=23,
            state="readonly",
            values=[
                "HR Round",
                "Technical Round",
                "Coding Round",
                "Aptitude Round",
                "Managerial Round",
                "Final Round",
                "Other"
            ]
        )

        self.round_combo.grid(
            row=0,
            column=3,
            padx=10
        )

        # Interview Date

        tk.Label(
            form,
            text="Interview Date"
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

        # Interview Time

        tk.Label(
            form,
            text="Interview Time"
        ).grid(
            row=1,
            column=2,
            padx=10
        )

        self.time_entry = tk.Entry(
            form,
            width=25
        )

        self.time_entry.grid(
            row=1,
            column=3,
            padx=10
        )

        # Interviewer

        tk.Label(
            form,
            text="Interviewer"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=8
        )

        self.interviewer_entry = tk.Entry(
            form,
            width=25
        )

        self.interviewer_entry.grid(
            row=2,
            column=1,
            padx=10
        )

        # Result

        tk.Label(
            form,
            text="Result"
        ).grid(
            row=2,
            column=2,
            padx=10
        )

        self.result_combo = ttk.Combobox(
            form,
            width=23,
            state="readonly",
            values=[
                "Pending",
                "Passed",
                "Failed",
                "Selected",
                "Rejected"
            ]
        )

        self.result_combo.grid(
            row=2,
            column=3,
            padx=10
        )

        # Feedback

        tk.Label(
            form,
            text="Feedback"
        ).grid(
            row=3,
            column=0,
            padx=10,
            pady=8
        )

        self.feedback_entry = tk.Entry(
            form,
            width=60
        )

        self.feedback_entry.grid(
            row=3,
            column=1,
            columnspan=3,
            padx=10,
            sticky="w"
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
            text="Add Interview",
            width=17,
            command=self.add_interview
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Update",
            width=17,
            command=self.update_interview
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Delete",
            width=17,
            command=self.delete_interview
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
            command=self.search_interviews
        ).pack(
            side="left"
        )

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_interviews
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
            "Round",
            "Date",
            "Time",
            "Interviewer",
            "Result",
            "Feedback"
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
                width=125,
                anchor="center"
            )

        self.table.column(
            "Feedback",
            width=250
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
            self.select_interview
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

                self.application_map[display] = application_id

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
    # LOAD INTERVIEWS
    # =====================================================

    def load_interviews(self):

        for item in self.table.get_children():
            self.table.delete(item)

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                i.interview_id,
                c.company_name,
                a.job_role,
                i.round_name,
                i.interview_date,
                i.interview_time,
                i.interviewer,
                i.result,
                i.feedback
            FROM interviews i
            JOIN applications a
                ON i.application_id = a.application_id
            JOIN companies c
                ON a.company_id = c.company_id
            ORDER BY i.interview_id DESC
        """

        try:

            cursor.execute(query)

            interviews = cursor.fetchall()

            for interview in interviews:

                self.table.insert(
                    "",
                    "end",
                    values=interview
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
    # ADD INTERVIEW
    # =====================================================

    def add_interview(self):

        application_display = (
            self.application_combo.get()
        )

        round_name = (
            self.round_combo.get()
        )

        interview_date = (
            self.date_entry.get().strip()
        )

        interview_time = (
            self.time_entry.get().strip()
        )

        interviewer = (
            self.interviewer_entry.get().strip()
        )

        result = (
            self.result_combo.get()
        )

        feedback = (
            self.feedback_entry.get().strip()
        )

        if not application_display:

            messagebox.showwarning(
                "Warning",
                "Select an application."
            )

            return

        if not round_name:

            messagebox.showwarning(
                "Warning",
                "Select interview round."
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
            INSERT INTO interviews
            (
                application_id,
                round_name,
                interview_date,
                interview_time,
                interviewer,
                result,
                feedback
            )
            VALUES
            (%s, %s, %s, %s, %s, %s, %s)
        """

        try:

            cursor.execute(
                query,
                (
                    application_id,
                    round_name,
                    interview_date or None,
                    interview_time or None,
                    interviewer or None,
                    result or "Pending",
                    feedback or None
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Interview added successfully!"
            )

            self.clear_form()
            self.load_interviews()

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
    # SELECT INTERVIEW
    # =====================================================

    def select_interview(self, event):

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

        application_id = self.get_application_id(
            self.selected_id
        )

        for display, app_id in self.application_map.items():

            if str(app_id) == str(application_id):

                self.application_combo.set(
                    display
                )

                break

        self.round_combo.set(
            values[3]
        )

        self.date_entry.delete(
            0,
            tk.END
        )

        self.date_entry.insert(
            0,
            values[4]
        )

        self.time_entry.delete(
            0,
            tk.END
        )

        self.time_entry.insert(
            0,
            values[5]
        )

        self.interviewer_entry.delete(
            0,
            tk.END
        )

        self.interviewer_entry.insert(
            0,
            values[6]
        )

        self.result_combo.set(
            values[7]
        )

        self.feedback_entry.delete(
            0,
            tk.END
        )

        self.feedback_entry.insert(
            0,
            values[8]
        )

    # =====================================================
    # GET APPLICATION ID
    # =====================================================

    def get_application_id(self, interview_id):

        connection = get_connection()

        if connection is None:
            return None

        cursor = connection.cursor()

        query = """
            SELECT application_id
            FROM interviews
            WHERE interview_id = %s
        """

        try:

            cursor.execute(
                query,
                (interview_id,)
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
    # UPDATE INTERVIEW
    # =====================================================

    def update_interview(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select an interview first."
            )

            return

        application_display = (
            self.application_combo.get()
        )

        application_id = self.application_map.get(
            application_display
        )

        round_name = (
            self.round_combo.get()
        )

        interview_date = (
            self.date_entry.get().strip()
        )

        interview_time = (
            self.time_entry.get().strip()
        )

        interviewer = (
            self.interviewer_entry.get().strip()
        )

        result = (
            self.result_combo.get()
        )

        feedback = (
            self.feedback_entry.get().strip()
        )

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            UPDATE interviews
            SET
                application_id = %s,
                round_name = %s,
                interview_date = %s,
                interview_time = %s,
                interviewer = %s,
                result = %s,
                feedback = %s
            WHERE interview_id = %s
        """

        try:

            cursor.execute(
                query,
                (
                    application_id,
                    round_name,
                    interview_date or None,
                    interview_time or None,
                    interviewer or None,
                    result or "Pending",
                    feedback or None,
                    self.selected_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Interview updated successfully!"
            )

            self.clear_form()
            self.load_interviews()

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
    # DELETE INTERVIEW
    # =====================================================

    def delete_interview(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select an interview first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this interview?"
        )

        if not confirm:
            return

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            DELETE FROM interviews
            WHERE interview_id = %s
        """

        try:

            cursor.execute(
                query,
                (self.selected_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Interview deleted successfully!"
            )

            self.clear_form()
            self.load_interviews()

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

    def search_interviews(self):

        keyword = (
            self.search_entry.get().strip()
        )

        for item in self.table.get_children():
            self.table.delete(item)

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                i.interview_id,
                c.company_name,
                a.job_role,
                i.round_name,
                i.interview_date,
                i.interview_time,
                i.interviewer,
                i.result,
                i.feedback
            FROM interviews i
            JOIN applications a
                ON i.application_id = a.application_id
            JOIN companies c
                ON a.company_id = c.company_id
            WHERE c.company_name LIKE %s
               OR a.job_role LIKE %s
               OR i.round_name LIKE %s
               OR i.interviewer LIKE %s
               OR i.result LIKE %s
            ORDER BY i.interview_id DESC
        """

        value = "%" + keyword + "%"

        try:

            cursor.execute(
                query,
                (
                    value,
                    value,
                    value,
                    value,
                    value
                )
            )

            interviews = cursor.fetchall()

            for interview in interviews:

                self.table.insert(
                    "",
                    "end",
                    values=interview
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

        self.application_combo.set("")

        self.round_combo.set("")

        self.date_entry.delete(
            0,
            tk.END
        )

        self.time_entry.delete(
            0,
            tk.END
        )

        self.interviewer_entry.delete(
            0,
            tk.END
        )

        self.result_combo.set("")

        self.feedback_entry.delete(
            0,
            tk.END
        )

        self.selected_id = None


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = InterviewUI(root)

    root.mainloop()