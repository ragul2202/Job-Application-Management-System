from database import get_connection


def add_application():
    print("\n========== ADD JOB APPLICATION ==========")

    try:
        company_id = int(input("Enter company ID: "))
    except ValueError:
        print("Company ID must be a number.")
        return

    job_role = input("Enter job role: ")
    application_date = input("Enter application date (YYYY-MM-DD): ")
    status = input("Enter application status: ")
    job_type = input("Enter job type (Full-Time/Part-Time/Internship): ")

    try:
        salary_min = float(input("Enter minimum salary: "))
        salary_max = float(input("Enter maximum salary: "))
    except ValueError:
        print("Salary must be a number.")
        return

    notes = input("Enter notes: ")

    connection = get_connection()
    cursor = connection.cursor()

    check_query = """
        SELECT company_id, company_name
        FROM companies
        WHERE company_id = %s
    """

    cursor.execute(check_query, (company_id,))
    company = cursor.fetchone()

    if company is None:
        print("\nCompany ID not found!")
        cursor.close()
        connection.close()
        return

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
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """

    values = (
        company_id,
        job_role,
        application_date,
        status,
        job_type,
        salary_min,
        salary_max,
        notes
    )

    cursor.execute(query, values)
    connection.commit()

    print("\nApplication added successfully!")
    print("Company:", company[1])

    cursor.close()
    connection.close()


def view_applications():
    print("\n========== ALL JOB APPLICATIONS ==========")

    connection = get_connection()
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
            a.salary_max
        FROM applications a
        JOIN companies c
        ON a.company_id = c.company_id
        ORDER BY a.application_id
    """

    cursor.execute(query)

    applications = cursor.fetchall()

    if not applications:
        print("No applications found.")
    else:
        print(
            "\nID | Company | Role | Date | Status | "
            "Type | Min Salary | Max Salary"
        )
        print("-" * 120)

        for application in applications:
            print(
                f"{application[0]} | "
                f"{application[1]} | "
                f"{application[2]} | "
                f"{application[3]} | "
                f"{application[4]} | "
                f"{application[5]} | "
                f"{application[6]} | "
                f"{application[7]}"
            )

    cursor.close()
    connection.close()


def search_applications():
    print("\n========== SEARCH APPLICATION ==========")

    keyword = input("Enter company name or job role: ")

    connection = get_connection()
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
            a.salary_max
        FROM applications a
        JOIN companies c
        ON a.company_id = c.company_id
        WHERE c.company_name LIKE %s
           OR a.job_role LIKE %s
        ORDER BY a.application_id
    """

    search_value = "%" + keyword + "%"

    cursor.execute(query, (search_value, search_value))

    results = cursor.fetchall()

    if not results:
        print("\nNo matching applications found.")
    else:
        print("\n========== SEARCH RESULTS ==========")

        for application in results:
            print("\nApplication ID :", application[0])
            print("Company        :", application[1])
            print("Job Role       :", application[2])
            print("Date           :", application[3])
            print("Status         :", application[4])
            print("Job Type       :", application[5])
            print("Salary Range   :", application[6], "-", application[7])

    cursor.close()
    connection.close()


def update_application():
    print("\n========== UPDATE APPLICATION ==========")

    try:
        application_id = int(input("Enter application ID: "))
    except ValueError:
        print("Application ID must be a number.")
        return

    new_status = input("Enter new status: ")
    new_notes = input("Enter new notes: ")

    connection = get_connection()
    cursor = connection.cursor()

    check_query = """
        SELECT application_id
        FROM applications
        WHERE application_id = %s
    """

    cursor.execute(check_query, (application_id,))

    application = cursor.fetchone()

    if application is None:
        print("\nApplication not found!")
        cursor.close()
        connection.close()
        return

    query = """
        UPDATE applications
        SET status = %s,
            notes = %s
        WHERE application_id = %s
    """

    cursor.execute(
        query,
        (new_status, new_notes, application_id)
    )

    connection.commit()

    print("\nApplication updated successfully!")

    cursor.close()
    connection.close()


def delete_application():
    print("\n========== DELETE APPLICATION ==========")

    try:
        application_id = int(input("Enter application ID: "))
    except ValueError:
        print("Application ID must be a number.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    check_query = """
        SELECT application_id, job_role
        FROM applications
        WHERE application_id = %s
    """

    cursor.execute(check_query, (application_id,))

    application = cursor.fetchone()

    if application is None:
        print("\nApplication not found!")
        cursor.close()
        connection.close()
        return

    confirm = input(
        f"Delete '{application[1]}' application? (yes/no): "
    )

    if confirm.lower() != "yes":
        print("Delete cancelled.")
        cursor.close()
        connection.close()
        return

    query = """
        DELETE FROM applications
        WHERE application_id = %s
    """

    cursor.execute(query, (application_id,))
    connection.commit()

    print("\nApplication deleted successfully!")

    cursor.close()
    connection.close()