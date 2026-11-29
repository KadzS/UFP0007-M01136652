from LabEquipment import (
    LabEquipment, 
    StudyLaptop,
    ArduinoKit,
    Calculator,
    Projector,
    Cable,
)

from loan import Loan
from datetime import date, datetime

equipment_list = []
loan_list = []
next_loan_id = 1

def display_menu():
    print("Welcome to the Lab Equipment Loan Management System")
    print("1. View all equipment")
    print("2. Search for equipment")
    print("3. Loan equipment")
    print("4. Return equipment")
    print("5. View all loans")
    print("6. Add new equipment")
    print("7. Remove equipment")
    print("8. Update equipment")
    print("9. Exit")

def add_equipment():
        print()
        print("1. Study Laptop")
        print("2. Arduino Kit")
        print("3. Calculator")
        print("4. Projector")
        print("5. Cable")
        print("6. Other Equipment")
        print("7. Back to Main Menu")

        choice = input("Enter your choice (1-7): ")

        if choice == "7":
                    return
        
        if choice not in ["1", "2", "3", "4", "5", "6"]:
             print("Invalid equipment choice. Please try again.")
             return

        equipment_id = input("Enter equipment ID: ").strip()
        name = input("Enter equipment name: ").strip()

        if not equipment_id or not name:
            print("Equipment ID and name cannot be empty.")
            return
    
        for item in equipment_list:
            if item.get_equipment_id() == equipment_id:
                print("Equipment ID already exists. Please try another ID.")
                return

        try:
            if choice == "1":
                battery_status = input("Enter battery status (Good, Fair, Poor): ")
                equipment = StudyLaptop(equipment_id, name, battery_status)

            elif choice == "2":
                component_count = int(input("Enter number of components: "))
                equipment = ArduinoKit(equipment_id, name, component_count)

            elif choice == "3":
                calculator_type = input("Enter calculator type (Scientific, Standard): ")
                equipment = Calculator(equipment_id, name, calculator_type)

            elif choice == "4":
                connection_type = input("Enter connection type (HDMI, VGA, Wireless): ")
                equipment = Projector(equipment_id, name, connection_type)

            elif choice == "5":
                connection_type = input("Enter connection type (HDMI, USB, Ethernet, VGA): ")
                equipment = Cable(equipment_id, name, connection_type)

            else:
                equipment = LabEquipment(equipment_id, name)

            equipment_list.append(equipment)

            print("Equipment has been added.")
            print(equipment.get_info())

        except ValueError as error:
            print("Error:", error)

def view_equipment():
     print()
     print("==== All Lab Equipment ====")

     if not equipment_list:
          print("No equipment has been added.")

     for equipment in equipment_list:
          print(equipment.get_info())
          print("------------------------")

def search_equipment():
    print()
    print("==== Search for Equipment ====")

    if not equipment_list:
        print("No equipment is available to search.")
        return

    equipment_id = input("Enter the equipment ID to search: ").strip()

    for equipment in equipment_list:
        if equipment.get_equipment_id() == equipment_id:
            print("Equipment has been found.")
            print(equipment.get_info())
            return

    print("Equipment ID not found.")

def remove_equipment():
    print()
    print("==== Remove Equipment ====")

    if not equipment_list:
        print("No equipment is available to be removed.")
        return

    equipment_id = input("Enter the equipment ID to remove: ").strip()

    for equipment in equipment_list:
        if equipment.get_equipment_id() == equipment_id:
            equipment_list.remove(equipment)
            print("Equipment has been removed.")
            return

    print("Equipment ID not found.")

def update_equipment():
     print()
     print("==== Update Equipment ====")

     if not equipment_list:
          print("No equipment is available to update.")
          return

     equipment_id = input("Enter equipment ID to update: ").strip()

     for equipment in equipment_list:
          if equipment.get_equipment_id() == equipment_id:

               print("Equipment found: ")
               print(equipment.get_info())

               new_name = input("Enter new equipment name: ").strip()

               try:
                    equipment.set_name(new_name)
                    print("Equipment name has been updated.")
                    print(equipment.get_info())

               except ValueError as errr:
                    print("Error:", error)

               return

          print("Equipment ID not found.")

def loan_equipment():
     global next_loan_id

     print()
     print("==== Loan Equipment ====")

     if not equipment_list:
          print("No equipment is available.")
          return

     equipment_id = input("Enter equipment ID: ").strip()
     equipment_found = None

     for equipment in equipment_list:
          if equipment.get_equipment_id() == equipment_id:
             equipment_found = equipment
             break

     if equipment_found is None:
          print("Equipment ID not found.")
          return

     if not equipment_found.is_available():
          print("This equipment is already on loan.")
          return
        
     student_name = input("Enter student name: ").strip()

     if not student_name:
          print("Student name cannot be empty. Please try again.")
          return

     loan_date = date.today()
     return_date = input("Enter expected return date in the format (DD-MM-YYYY): ").strip()

     try:
          return_date = datetime.strptime(return_date, "%d-%m-%Y").date()

          if return_date <= loan_date:
               print("Return date must be after today's date.")
               return

          loan = Loan(
              next_loan_id,
              equipment_id,
              student_name,
              loan_date.isoformat(),
              return_date
         )

          loan_list.append(loan)
          equipment_found.set_available(False)

          print("Equipment has been loaned successfully.")
          print(loan.get_info())

          next_loan_id = next_loan_id + 1

     except ValueError as error:
          print("Error:", error)

def return_equipment():
     print()
     print("==== Return Equipment ====")

     if not loan_list:
          print("There are no loan records found.")
          return

     equipment_id = input("Enter equipment ID: ").strip()

     for loan in loan_list:
          if loan.get_equipment_id() == equipment_id:

               if loan.get_returned() is True:
                    print("This equipment has already been returned.")
                    return

               for equipment in equipment_list:
                    if equipment.get_equipment_id() == equipment_id:
                        equipment.set_available(True)
                        loan.mark_returned()

                        print("Equipment has been successfully returned.")
                        print(loan.get_info())
                        return
     print("No active loan found for this equipment ID.")

def view_loans():
     print()
     print("==== View All Loan Records ====")

     if not loan_list:
          print("No loan records are available")
          return

     for loan in loan_list:
          loan_info = loan.get_info()

          if loan.get_returned() is True:
               status = "Returned"
          else:
               status = "On loan"

          print("Loan ID:", loan_info["Loan ID"])
          print("Equipment ID:", loan_info["Equipment ID"])
          print("Student Name:", loan_info["Student Name"])
          print("Loan Date:", loan_info["Loan Date"])
          print("Return Date:", loan_info["Return Date"])
          print("Status:", status)
          print("----------------------")
                    
def main():
     while True:
          display_menu()

          choice = input("Enter your choice (1-8): ")

          if choice == "1":
               view_equipment()

          elif choice == "2":
               search_equipment()

          elif choice == "3":
               loan_equipment()

          elif choice == "4":
               return_equipment()

          elif choice == "5":
               view_loans()
          
          elif choice == "6":
               add_equipment()

          elif choice == "7":
               remove_equipment()

          elif choice == "8":
               update_equipment()

          elif choice == "9":
               print("Thank you for using this system.")
               break

          else:
               print("Invalid number choice. Please try again.")

if __name__ == "__main__":
     main()