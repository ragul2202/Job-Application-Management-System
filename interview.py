from database import get_connection


def add_interview():
    print("\n========== ADD INTERVIEW ==========")

    try:
        application_id = int(input("Enter application ID: "))
    except ValueError:
        print("Application ID must be a number.")
        return

    round_name = input("Enter interview round: ")
    interview_date = input("Enter interview date (YYYY-MM-DD): ")
    interview_time = input("Enter interview time (HH:MM:SS): ")
    interviewer = input("Enter interviewer name: ")
    result = input("Enter result (Pending/Passed/Failed): ")
    feedback = input("Enter feedback: ")

    connection = get_connection()
    cursor = connection.cursor()

    # Check whether application exists
    check_query = """
        SELECT
            a.application_id,
            c.company_name,
            a.job_role
        FROM applications a
        JOIN companies c
        ON a.company_id = c.company_id
        WHERE a.application_id = %s
    """

    cursor.execute(check_query, (application_id,))
    application = cursor.fetchone()

    if application is None:
        print("\nApplication ID not found!")
        cursor.close()
        connection.close()
        return

    # Insert interview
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
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        application_id,
        round_name,
        interview_date,
        interview_time,
        interviewer,
        result,
        feedback
    )

    cursor.execute(query, values)

    connection.commit()

    print("\nInterview added successfully!")
    print("Company:", application[1])
    print("Job Role:", application[2])

    cursor.close()
    connection.close()


def view_interviews():
    print("\n========== ALL INTERVIEWS ==========")

    connection = get_connection()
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
            i.result
        FROM interviews i
        JOIN applications a
        ON i.application_id = a.application_id
        JOIN companies c
        ON a.company_id = c.company_id
        ORDER BY i.interview_date
    """

    cursor.execute(query)

    interviews = cursor.fetchall()

    if not interviews:
        print("No interviews found.")
    else:
        print(
            "\nID | Company | Role | Round | Date | "
            "Time | Interviewer | Result"
        )
        print("-" * 120)

        for interview in interviews:
            print(
                f"{interview[0]} | "
                f"{interview[1]} | "
                f"{interview[2]} | "
                f"{interview[3]} | "
                f"{interview[4]} | "
                f"{interview[5]} | "
                f"{interview[6]} | "
                f"{interview[7]}"
            )

    cursor.close()
    connection.close()