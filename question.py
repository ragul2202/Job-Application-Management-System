from database import get_connection


def add_question():
    print("\n========== ADD INTERVIEW QUESTION ==========")

    try:
        interview_id = int(input("Enter interview ID: "))
    except ValueError:
        print("Interview ID must be a number.")
        return

    question = input("Enter interview question: ")
    category = input("Enter category (Python/SQL/HR/etc): ")
    difficulty = input("Enter difficulty (Easy/Medium/Hard): ")

    connection = get_connection()
    cursor = connection.cursor()

    # Check whether interview exists
    check_query = """
        SELECT
            i.interview_id,
            c.company_name,
            i.round_name
        FROM interviews i
        JOIN applications a
            ON i.application_id = a.application_id
        JOIN companies c
            ON a.company_id = c.company_id
        WHERE i.interview_id = %s
    """

    cursor.execute(check_query, (interview_id,))
    interview = cursor.fetchone()

    if interview is None:
        print("\nInterview ID not found!")
        cursor.close()
        connection.close()
        return

    # Insert question
    query = """
        INSERT INTO interview_questions
        (
            interview_id,
            question,
            category,
            difficulty
        )
        VALUES (%s, %s, %s, %s)
    """

    values = (
        interview_id,
        question,
        category,
        difficulty
    )

    cursor.execute(query, values)
    connection.commit()

    print("\nInterview question added successfully!")
    print("Company:", interview[1])
    print("Round:", interview[2])

    cursor.close()
    connection.close()


def view_questions():
    print("\n========== ALL INTERVIEW QUESTIONS ==========")

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            q.question_id,
            c.company_name,
            a.job_role,
            i.round_name,
            q.question,
            q.category,
            q.difficulty
        FROM interview_questions q
        JOIN interviews i
            ON q.interview_id = i.interview_id
        JOIN applications a
            ON i.application_id = a.application_id
        JOIN companies c
            ON a.company_id = c.company_id
        ORDER BY q.question_id
    """

    cursor.execute(query)

    questions = cursor.fetchall()

    if not questions:
        print("No interview questions found.")
    else:
        for q in questions:
            print("\n------------------------------------------")
            print("Question ID :", q[0])
            print("Company     :", q[1])
            print("Job Role    :", q[2])
            print("Round       :", q[3])
            print("Question    :", q[4])
            print("Category    :", q[5])
            print("Difficulty  :", q[6])

    cursor.close()
    connection.close()