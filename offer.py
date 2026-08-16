from database import get_connection


def add_offer():
    print("\n========== ADD JOB OFFER ==========")

    try:
        application_id = int(input("Enter application ID: "))
    except ValueError:
        print("Application ID must be a number.")
        return

    try:
        offered_salary = float(input("Enter offered salary: "))
    except ValueError:
        print("Salary must be a number.")
        return

    joining_date = input("Enter joining date (YYYY-MM-DD): ")
    offer_status = input("Enter offer status (Pending/Accepted/Rejected): ")
    remarks = input("Enter remarks: ")

    connection = get_connection()
    cursor = connection.cursor()

    # Check application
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

    query = """
        INSERT INTO offers
        (
            application_id,
            offered_salary,
            joining_date,
            offer_status,
            remarks
        )
        VALUES (%s, %s, %s, %s, %s)
    """

    values = (
        application_id,
        offered_salary,
        joining_date,
        offer_status,
        remarks
    )

    cursor.execute(query, values)
    connection.commit()

    print("\nOffer added successfully!")
    print("Company:", application[1])
    print("Job Role:", application[2])

    cursor.close()
    connection.close()


def view_offers():
    print("\n========== ALL JOB OFFERS ==========")

    connection = get_connection()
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
        ORDER BY o.offer_id
    """

    cursor.execute(query)

    offers = cursor.fetchall()

    if not offers:
        print("No offers found.")
    else:
        for offer in offers:
            print("\n------------------------------------------")
            print("Offer ID      :", offer[0])
            print("Company       :", offer[1])
            print("Job Role      :", offer[2])
            print("Salary        :", offer[3])
            print("Joining Date  :", offer[4])
            print("Status        :", offer[5])
            print("Remarks       :", offer[6])

    cursor.close()
    connection.close()