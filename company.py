from database import get_connection


def add_company():
    print("\n========== ADD COMPANY ==========")

    name = input("Enter company name: ").strip()
    industry = input("Enter industry: ").strip()
    location = input("Enter location: ").strip()
    website = input("Enter website: ").strip()

    if not name:
        print("Company name cannot be empty.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    # Check duplicate company
    check_query = """
        SELECT company_id
        FROM companies
        WHERE company_name = %s
    """

    cursor.execute(check_query, (name,))

    existing_company = cursor.fetchone()

    if existing_company:
        print("\nCompany already exists!")
        cursor.close()
        connection.close()
        return

    query = """
        INSERT INTO companies
        (company_name, industry, location, website)
        VALUES (%s, %s, %s, %s)
    """

    values = (
        name,
        industry,
        location,
        website
    )

    cursor.execute(query, values)
    connection.commit()

    print("\nCompany added successfully!")

    cursor.close()
    connection.close()


def view_companies():
    print("\n========== ALL COMPANIES ==========")

    connection = get_connection()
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

    cursor.execute(query)

    companies = cursor.fetchall()

    if not companies:
        print("No companies found.")
    else:
        for company in companies:
            print("\n------------------------------------------")
            print("Company ID :", company[0])
            print("Name       :", company[1])
            print("Industry   :", company[2])
            print("Location   :", company[3])
            print("Website    :", company[4])

    cursor.close()
    connection.close()


def search_companies():
    print("\n========== SEARCH COMPANY ==========")

    keyword = input("Enter company name or industry: ").strip()

    connection = get_connection()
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
        ORDER BY company_id
    """

    search_value = "%" + keyword + "%"

    cursor.execute(
        query,
        (search_value, search_value)
    )

    companies = cursor.fetchall()

    if not companies:
        print("\nNo matching companies found.")
    else:
        for company in companies:
            print("\n------------------------------------------")
            print("Company ID :", company[0])
            print("Name       :", company[1])
            print("Industry   :", company[2])
            print("Location   :", company[3])
            print("Website    :", company[4])

    cursor.close()
    connection.close()


def update_company():
    print("\n========== UPDATE COMPANY ==========")

    try:
        company_id = int(input("Enter company ID: "))
    except ValueError:
        print("Company ID must be a number.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    check_query = """
        SELECT company_id, company_name
        FROM companies
        WHERE company_id = %s
    """

    cursor.execute(
        check_query,
        (company_id,)
    )

    company = cursor.fetchone()

    if company is None:
        print("\nCompany not found!")
        cursor.close()
        connection.close()
        return

    print("\nCurrent company:", company[1])

    new_name = input("Enter new company name: ").strip()
    new_industry = input("Enter new industry: ").strip()
    new_location = input("Enter new location: ").strip()
    new_website = input("Enter new website: ").strip()

    if not new_name:
        print("Company name cannot be empty.")
        cursor.close()
        connection.close()
        return

    query = """
        UPDATE companies
        SET
            company_name = %s,
            industry = %s,
            location = %s,
            website = %s
        WHERE company_id = %s
    """

    values = (
        new_name,
        new_industry,
        new_location,
        new_website,
        company_id
    )

    cursor.execute(query, values)
    connection.commit()

    print("\nCompany updated successfully!")

    cursor.close()
    connection.close()


def delete_company():
    print("\n========== DELETE COMPANY ==========")

    try:
        company_id = int(input("Enter company ID: "))
    except ValueError:
        print("Company ID must be a number.")
        return

    connection = get_connection()
    cursor = connection.cursor()

    check_query = """
        SELECT company_id, company_name
        FROM companies
        WHERE company_id = %s
    """

    cursor.execute(
        check_query,
        (company_id,)
    )

    company = cursor.fetchone()

    if company is None:
        print("\nCompany not found!")
        cursor.close()
        connection.close()
        return

    print("\nCompany:", company[1])

    confirm = input(
        "Delete this company? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Delete cancelled.")
        cursor.close()
        connection.close()
        return

    query = """
        DELETE FROM companies
        WHERE company_id = %s
    """

    cursor.execute(
        query,
        (company_id,)
    )

    connection.commit()

    print("\nCompany deleted successfully!")

    cursor.close()
    connection.close()