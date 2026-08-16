import tkinter as tk
from tkinter import ttk, messagebox
from database import get_connection


class QuestionUI:

    def __init__(self, root):

        self.root = root
        self.root.title("Interview Question Management")
        self.root.geometry("1200x700")

        self.selected_id = None
        self.interview_map = {}

        self.create_ui()
        self.load_interviews()
        self.load_questions()

    # =====================================================
    # CREATE UI
    # =====================================================

    def create_ui(self):

        title = tk.Label(
            self.root,
            text="INTERVIEW QUESTION MANAGEMENT",
            font=("Arial", 22, "bold")
        )

        title.pack(pady=15)

        # =================================================
        # FORM
        # =================================================

        form = tk.Frame(self.root)
        form.pack(pady=10)

        # Interview

        tk.Label(
            form,
            text="Interview"
        ).grid(
            row=0,
            column=0,
            padx=10,
            pady=8
        )

        self.interview_combo = ttk.Combobox(
            form,
            width=35,
            state="readonly"
        )

        self.interview_combo.grid(
            row=0,
            column=1,
            padx=10
        )

        # Category

        tk.Label(
            form,
            text="Category"
        ).grid(
            row=0,
            column=2,
            padx=10
        )

        self.category_combo = ttk.Combobox(
            form,
            width=23,
            state="readonly",
            values=[
                "Technical",
                "Coding",
                "HR",
                "Aptitude",
                "Behavioral",
                "Project",
                "Database",
                "Other"
            ]
        )

        self.category_combo.grid(
            row=0,
            column=3,
            padx=10
        )

        # Question

        tk.Label(
            form,
            text="Question"
        ).grid(
            row=1,
            column=0,
            padx=10,
            pady=8
        )

        self.question_text = tk.Text(
            form,
            width=65,
            height=5
        )

        self.question_text.grid(
            row=1,
            column=1,
            columnspan=3,
            padx=10
        )

        # Difficulty

        tk.Label(
            form,
            text="Difficulty"
        ).grid(
            row=2,
            column=0,
            padx=10,
            pady=8
        )

        self.difficulty_combo = ttk.Combobox(
            form,
            width=23,
            state="readonly",
            values=[
                "Easy",
                "Medium",
                "Hard"
            ]
        )

        self.difficulty_combo.grid(
            row=2,
            column=1,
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
            text="Add Question",
            width=17,
            command=self.add_question
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Update",
            width=17,
            command=self.update_question
        ).pack(
            side="left",
            padx=5
        )

        tk.Button(
            button_frame,
            text="Delete",
            width=17,
            command=self.delete_question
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
            command=self.search_questions
        ).pack(
            side="left"
        )

        tk.Button(
            search_frame,
            text="Show All",
            command=self.load_questions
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
            "Interview",
            "Question",
            "Category",
            "Difficulty"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        self.table.heading(
            "ID",
            text="ID"
        )

        self.table.heading(
            "Interview",
            text="Interview"
        )

        self.table.heading(
            "Question",
            text="Question"
        )

        self.table.heading(
            "Category",
            text="Category"
        )

        self.table.heading(
            "Difficulty",
            text="Difficulty"
        )

        self.table.column(
            "ID",
            width=60,
            anchor="center"
        )

        self.table.column(
            "Interview",
            width=300,
            anchor="center"
        )

        self.table.column(
            "Question",
            width=250
        )

        self.table.column(
            "Category",
            width=130,
            anchor="center"
        )

        self.table.column(
            "Difficulty",
            width=110,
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
            self.select_question
        )

    # =====================================================
    # LOAD INTERVIEWS
    # =====================================================

    def load_interviews(self):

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
                i.interview_date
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

            self.interview_map.clear()

            values = []

            for (
                interview_id,
                company_name,
                job_role,
                round_name,
                interview_date
            ) in interviews:

                display = (
                    str(interview_id)
                    + " - "
                    + company_name
                    + " - "
                    + job_role
                    + " - "
                    + round_name
                )

                self.interview_map[
                    display
                ] = interview_id

                values.append(display)

            self.interview_combo["values"] = values

        except Exception as error:

            messagebox.showerror(
                "Database Error",
                str(error)
            )

        finally:

            cursor.close()
            connection.close()

    # =====================================================
    # LOAD QUESTIONS
    # =====================================================

    def load_questions(self):

        for item in self.table.get_children():
            self.table.delete(item)

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            SELECT
                q.question_id,
                q.interview_id,
                q.question,
                q.category,
                q.difficulty
            FROM interview_questions q
            ORDER BY q.question_id DESC
        """

        try:

            cursor.execute(query)

            questions = cursor.fetchall()

            for question in questions:

                question_id = question[0]
                interview_id = question[1]

                interview_display = (
                    self.get_interview_display(
                        interview_id
                    )
                )

                self.table.insert(
                    "",
                    "end",
                    values=(
                        question_id,
                        interview_display,
                        question[2],
                        question[3],
                        question[4]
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
    # GET INTERVIEW DISPLAY
    # =====================================================

    def get_interview_display(
        self,
        interview_id
    ):

        for display, value in self.interview_map.items():

            if str(value) == str(interview_id):

                return display

        return str(interview_id)

    # =====================================================
    # ADD QUESTION
    # =====================================================

    def add_question(self):

        interview_display = (
            self.interview_combo.get()
        )

        question = (
            self.question_text
            .get("1.0", tk.END)
            .strip()
        )

        category = (
            self.category_combo.get()
        )

        difficulty = (
            self.difficulty_combo.get()
        )

        if not interview_display:

            messagebox.showwarning(
                "Warning",
                "Select an interview."
            )

            return

        if not question:

            messagebox.showwarning(
                "Warning",
                "Enter the question."
            )

            return

        interview_id = self.interview_map.get(
            interview_display
        )

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            INSERT INTO interview_questions
            (
                interview_id,
                question,
                category,
                difficulty
            )
            VALUES
            (%s, %s, %s, %s)
        """

        try:

            cursor.execute(
                query,
                (
                    interview_id,
                    question,
                    category or None,
                    difficulty or None
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Question added successfully!"
            )

            self.clear_form()
            self.load_questions()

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
    # SELECT QUESTION
    # =====================================================

    def select_question(self, event):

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

        interview_id = (
            self.get_question_interview_id(
                self.selected_id
            )
        )

        for display, value in self.interview_map.items():

            if str(value) == str(interview_id):

                self.interview_combo.set(
                    display
                )

                break

        self.question_text.delete(
            "1.0",
            tk.END
        )

        self.question_text.insert(
            "1.0",
            values[2]
        )

        self.category_combo.set(
            values[3]
        )

        self.difficulty_combo.set(
            values[4]
        )

    # =====================================================
    # GET QUESTION INTERVIEW ID
    # =====================================================

    def get_question_interview_id(
        self,
        question_id
    ):

        connection = get_connection()

        if connection is None:
            return None

        cursor = connection.cursor()

        query = """
            SELECT interview_id
            FROM interview_questions
            WHERE question_id = %s
        """

        try:

            cursor.execute(
                query,
                (question_id,)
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
    # UPDATE QUESTION
    # =====================================================

    def update_question(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select a question first."
            )

            return

        interview_display = (
            self.interview_combo.get()
        )

        interview_id = self.interview_map.get(
            interview_display
        )

        question = (
            self.question_text
            .get("1.0", tk.END)
            .strip()
        )

        category = (
            self.category_combo.get()
        )

        difficulty = (
            self.difficulty_combo.get()
        )

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            UPDATE interview_questions
            SET
                interview_id = %s,
                question = %s,
                category = %s,
                difficulty = %s
            WHERE question_id = %s
        """

        try:

            cursor.execute(
                query,
                (
                    interview_id,
                    question,
                    category or None,
                    difficulty or None,
                    self.selected_id
                )
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Question updated successfully!"
            )

            self.clear_form()
            self.load_questions()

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
    # DELETE QUESTION
    # =====================================================

    def delete_question(self):

        if self.selected_id is None:

            messagebox.showwarning(
                "Warning",
                "Select a question first."
            )

            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this question?"
        )

        if not confirm:
            return

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        query = """
            DELETE FROM interview_questions
            WHERE question_id = %s
        """

        try:

            cursor.execute(
                query,
                (self.selected_id,)
            )

            connection.commit()

            messagebox.showinfo(
                "Success",
                "Question deleted successfully!"
            )

            self.clear_form()
            self.load_questions()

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

    def search_questions(self):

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
                q.question_id,
                q.interview_id,
                q.question,
                q.category,
                q.difficulty
            FROM interview_questions q
            WHERE q.question LIKE %s
               OR q.category LIKE %s
               OR q.difficulty LIKE %s
            ORDER BY q.question_id DESC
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

            questions = cursor.fetchall()

            for question in questions:

                interview_display = (
                    self.get_interview_display(
                        question[1]
                    )
                )

                self.table.insert(
                    "",
                    "end",
                    values=(
                        question[0],
                        interview_display,
                        question[2],
                        question[3],
                        question[4]
                    )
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

        self.interview_combo.set("")

        self.question_text.delete(
            "1.0",
            tk.END
        )

        self.category_combo.set("")

        self.difficulty_combo.set("")

        self.selected_id = None


# =========================================================
# RUN
# =========================================================

if __name__ == "__main__":

    root = tk.Tk()

    app = QuestionUI(root)

    root.mainloop()