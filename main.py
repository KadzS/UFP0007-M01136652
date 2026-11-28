from LabEquipment import (
    LabEquipment, 
    StudyLaptop,
    ArduinoKit,
    Calculator,
    Projector,
    AudioRecorder,
    Cable,
)

from loan import Loan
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
    print("8. Exit")

def add_equipment():
        print()
        print("1. Study Laptop")
        print("2. Arduino Kit")
        print("3. Calculator")
        print("4. Projector")
        print("5. Audio Recorder")
        print("6. Cable")
        print("7. Other Equipment")
        print("8. Back to Main Menu")

        choice = input("Enter your choice (1-8): ")

        if choice == "8":
                    return
        
        if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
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
                recording_format = input("Enter recording format (MP3, WAV, AAC): ")
                equipment = AudioRecorder(equipment_id, name, recording_format)

            elif choice == "6":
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
     print("All Lab Equipment")

     if not equipment_list:
          print("No equipment has been added.")

     for equipment in equipment_list:
          print(equipment.get_info())
          print("------------------")

def search_equipment():
    print()
    print("Search for Equipment")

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
    print("Remove Equipment")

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

def main():
     while True:
          display_menu()

          choice = input("Enter your choice (1-8): ")

          if choice == "1":
               view_equipment()

          elif choice == "2":
               search_equipment()

          elif choice == "3":
               print("Loan equipment function is not ready yet.")

          elif choice == "4":
               print("Return equipment function is not ready yet.")

          elif choice == "5":
               print("View loans function is not ready yet.")
          
          elif choice == "6":
               add_equipment()

          elif choice == "7":
               remove_equipment()

          elif choice == "8":
               print("Thank you for using this system.")
               break

          else:
               print("Invalid number choice. Please try again.")

if __name__ == "__main__":
     main()