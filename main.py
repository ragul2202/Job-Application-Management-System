from company import (
    add_company,
    view_companies,
    search_companies,
    update_company,
    delete_company
)

from application import (
    add_application,
    view_applications,
    search_applications,
    update_application,
    delete_application
)

from interview import (
    add_interview,
    view_interviews
)

from question import (
    add_question,
    view_questions
)

from offer import (
    add_offer,
    view_offers
)

from analytics import show_analytics


def show_menu():

    print("\n==============================================")
    print("     JOB APPLICATION MANAGEMENT SYSTEM")
    print("==============================================")

    print("1.  Add Company")
    print("2.  View Companies")
    print("3.  Search Companies")
    print("4.  Update Company")
    print("5.  Delete Company")

    print("6.  Add Job Application")
    print("7.  View Applications")
    print("8.  Search Applications")
    print("9.  Update Application")
    print("10. Delete Application")

    print("11. Add Interview")
    print("12. View Interviews")

    print("13. Add Interview Question")
    print("14. View Interview Questions")

    print("15. Add Job Offer")
    print("16. View Offers")

    print("17. Analytics")

    print("0.  Exit")


while True:

    try:

        show_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_company()

        elif choice == "2":
            view_companies()

        elif choice == "3":
            search_companies()

        elif choice == "4":
            update_company()

        elif choice == "5":
            delete_company()

        elif choice == "6":
            add_application()

        elif choice == "7":
            view_applications()

        elif choice == "8":
            search_applications()

        elif choice == "9":
            update_application()

        elif choice == "10":
            delete_application()

        elif choice == "11":
            add_interview()

        elif choice == "12":
            view_interviews()

        elif choice == "13":
            add_question()

        elif choice == "14":
            view_questions()

        elif choice == "15":
            add_offer()

        elif choice == "16":
            view_offers()

        elif choice == "17":
            show_analytics()

        elif choice == "0":

            print("\nThank you for using the system!")
            print("Goodbye!")
            break

        else:

            print("\nInvalid option.")
            print("Please select a valid menu option.")

    except KeyboardInterrupt:

        print("\n\nProgram stopped by user.")
        break

    except Exception as error:

        print("\nSomething went wrong.")
        print("Error:", error)