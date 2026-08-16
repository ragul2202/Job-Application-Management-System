from database import get_connection


def show_analytics():
    connection = get_connection()
    cursor = connection.cursor()

    print("\n==============================================")
    print("              APPLICATION ANALYTICS")
    print("==============================================")

    # Total applications
    cursor.execute("""
        SELECT COUNT(*)
        FROM applications
    """)

    total_applications = cursor.fetchone()[0]

    # Total interviews
    cursor.execute("""
        SELECT COUNT(*)
        FROM interviews
    """)

    total_interviews = cursor.fetchone()[0]

    # Total questions
    cursor.execute("""
        SELECT COUNT(*)
        FROM interview_questions
    """)

    total_questions = cursor.fetchone()[0]

    # Total offers
    cursor.execute("""
        SELECT COUNT(*)
        FROM offers
    """)

    total_offers = cursor.fetchone()[0]

    # Selected applications
    cursor.execute("""
        SELECT COUNT(*)
        FROM applications
        WHERE status = 'Selected'
    """)

    selected = cursor.fetchone()[0]

    # Pending interviews
    cursor.execute("""
        SELECT COUNT(*)
        FROM interviews
        WHERE result = 'Pending'
    """)

    pending_interviews = cursor.fetchone()[0]

    # Average salary
    cursor.execute("""
        SELECT AVG(salary_max)
        FROM applications
        WHERE salary_max IS NOT NULL
    """)

    average_salary = cursor.fetchone()[0]

    print("\nTotal Applications :", total_applications)
    print("Total Interviews   :", total_interviews)
    print("Interview Questions :", total_questions)
    print("Total Offers       :", total_offers)
    print("Selected Jobs      :", selected)
    print("Pending Interviews :", pending_interviews)

    if average_salary is not None:
        print(
            "Average Expected Salary :",
            round(average_salary, 2)
        )
    else:
        print("Average Expected Salary : No data")

    # Status-wise applications
    print("\n========== APPLICATION STATUS ==========")

    cursor.execute("""
        SELECT status, COUNT(*)
        FROM applications
        GROUP BY status
    """)

    statuses = cursor.fetchall()

    for status in statuses:
        print(f"{status[0]} : {status[1]}")

    # Company-wise applications
    print("\n========== COMPANY-WISE APPLICATIONS ==========")

    cursor.execute("""
        SELECT
            c.company_name,
            COUNT(a.application_id)
        FROM companies c
        LEFT JOIN applications a
            ON c.company_id = a.company_id
        GROUP BY c.company_id, c.company_name
        ORDER BY COUNT(a.application_id) DESC
    """)

    company_data = cursor.fetchall()

    for company in company_data:
        print(f"{company[0]} : {company[1]} applications")

    cursor.close()
    connection.close()