from LabEquipment import (
    LabEquipment, 
    StudyLaptop,
    ArduinoKit,
    Calculator,
    Projector,
    Cable, )

from loan import Loan
from datetime import date, datetime
import csv

equipment_list = []
loan_list = []
next_loan_id = 1

def display_menu():
    print("==== Lab Equipment Loan Management System ====")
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
             print("Invalid choice. Please try again.")
             return

        equipment_id = input("Enter equipment ID: ").strip()
        name = input("Enter equipment name: ").strip()

        if not equipment_id or not name:
            print("Equipment ID and name cannot be empty.")
            return 
        for item in equipment_list:
            if item.get_equipment_id() == equipment_id:
                print("Equipment ID already exists.")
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

            print("Equipment has been added succesfully.")
            print(equipment.get_info())

        except ValueError as error:
            print("Error:", error)

def view_equipment():
     print()
     print("==== All Lab Equipment ====")

     if not equipment_list:
          print("No equipment available.")
          return
     for equipment in equipment_list:
          print(equipment.get_info())
          print("------------------------")

def search_equipment():
    print()
    print("==== Search for Equipment ====")
    equipment_id = input("Enter the equipment ID to search: ").strip()

    if not equipment_list:
        print("No equipment is available to search.")
        return 
    for equipment in equipment_list:
        if equipment.get_equipment_id() == equipment_id:
            print("Equipment has been found.")
            print(equipment.get_info())
            return

    print("Equipment ID not found.")

def remove_equipment():
    print()
    print("==== Remove Equipment ====")
    equipment_id = input("Enter the equipment ID to remove: ").strip()

    if not equipment_list:
        print("No equipment is available to be removed.")
        return 
    for equipment in equipment_list:
        if equipment.get_equipment_id() == equipment_id:
            equipment_list.remove(equipment)
            print("Equipment has been removed.")
            return

    print("Equipment ID not found.")

def update_equipment():
     print()
     print("==== Update Equipment ====")
     equipment_id = input("Enter equipment ID to update: ").strip()

     if not equipment_list:
          print("No equipment is available to update.")
          return 
     for equipment in equipment_list:
          if equipment.get_equipment_id() == equipment_id: 
               print("Equipment found: ")
               print(equipment.get_info())

               new_name = input("Enter new equipment name: ").strip()

               try:
                    equipment.set_name(new_name)
                    print("Equipment name has been updated.")
                    print(equipment.get_info())

               except ValueError as error:
                    print("Error:", error) 
               return

          print("Equipment ID not found.")

def loan_equipment():
     global next_loan_id

     print()
     print("==== Loan Equipment ====")
     equipment_id = input("Enter equipment ID: ").strip()
     equipment_found = None

     if not equipment_list:
          print("Equipment is on loan.")
          return 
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
     return_date = input("Enter expected return date (DD-MM-YYYY): ").strip()

     try:
          return_date = datetime.strptime(return_date, "%d-%m-%Y").date()

          if return_date <= loan_date:
               print("Return date must be after today's date.")
               return

          loan = Loan(
              next_loan_id, equipment_id, student_name, loan_date.isoformat(), return_date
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
     equipment_id = input("Enter equipment ID: ").strip()

     if not loan_list:
          print("There are no loan records found.")
          return 
     for loan in loan_list:
          if loan.get_equipment_id() == equipment_id:

               if loan.get_returned():
                    print("Equipment has already been returned.")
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
          print("-------------------------------------")

def save_equipment():
     print("Saving", len(equipment_list), "items")

     with open("equipment.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Equipment ID", "Name", "Type", "Extra Detail", "Available"])
        
        for equipment in equipment_list:
             equipment_type = equipment.get_type()
             detail = ""

             if equipment.get_type() == "Study Laptop":
                  detail = equipment.get_battery_status()
             elif equipment.get_type() == "Arduino Kit":
                  detail = equipment.get_component_count()
             elif equipment.get_type() == "Calculator":
                  detail = equipment.get_calculator_type()
             elif equipment.get_type() == "Projector" or equipment.get_type() == "Cable":
                  detail = equipment.get_connection_type()

             writer.writerow(
                  [equipment.get_equipment_id(),
                   equipment.get_name(),
                   equipment.get_type(),
                   detail,
                   equipment.is_available()])
             
     print("Equipment data has been saved.")

def load_loans():
     try:
          with open("loans.csv", "r", newline="") as file:
               reader = csv.DictReader(file)

               for row in reader:
                    loan_id = int(row["Loan ID"])
                    equipment_id = row["Equipment ID"]
                    student_name = row["Student Name"]
                    loan_date = row["Loan Date"]
                    return_date = row["Return Date"]
                    returned = row["Returned"] == "True"

                    loan = Loan(loan_id, equipment_id, student_name, loan_date, return_date)
                    if returned:
                         loan.mark_returned()

                    loan_list.append(loan)

          print("Loan data has been loaded.")

     except FileNotFoundError:
          print("No saved loan records were found.")

def save_loans():
     print("Saving", len(loan_list), "loan records")

     with open("loans.csv", "w", newline="") as file:
          writer = csv.writer(file)

          writer.writerow(["Loan ID", "Equipment ID", "Student Name", "Loan Date", "Return Date", "Returned"])

          for loan in loan_list:
               loan_info = loan.get_info()

               writer. writerow([
                    loan_info["Loan ID"],
                    loan_info["Equipment ID"],
                    loan_info["Student Name"],
                    loan_info["Loan Date"],
                    loan_info["Return Date"],
                    loan.get_returned()  ])

               print("Loan data has been saved.")

def load_equipment():
     try:
          with open("equipment.csv", "r", newline="") as file:
             reader = csv.DictReader(file)

             for row in reader:
                  equipment_id = row["Equipment ID"]
                  name = row["Name"]
                  equipment_type = row["Type"]
                  extra_detail = row["Extra Detail"]

                  if equipment_type == " Study Laptop":
                       equipment = StudyLaptop(equipment_id, name, extra_detail)
                  elif equipment_type == "Arduino Kit":
                        equipment = ArduinoKit(equipment_id, name, int(extra_detail))
                  elif equipment_type == "Calculator":
                        equipment = Calculator(equipment_id, name, extra_detail)
                  elif equipment_type == "Projector":
                        equipment = Projector(equipment_id, name, extra_detail)
                  elif equipment_type == "Cable":
                        equipment = Cable(equipment_id, name, extra_detail)
                  else:
                       equipment = LabEquipment(equipment_id, name)

                  equipment.set_available(row["Available"] == "True")

                  equipment_list.append(equipment)

             print("Equipment data has been loaded.")

     except FileNotFoundError:
          print("No saved equipment was found.")
                                           
def main():
     load_equipment()
     load_loans()
     
     while True:
          display_menu()

          choice = input("Enter your choice (1-9): ")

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
               save_equipment()
               save_loans()
               print("Thank you for using this system.")
               break

          else:
               print("Invalid number choice. Please try again.")

if __name__ == "__main__":
     main()