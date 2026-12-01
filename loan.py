class Loan:
         def __init__(self, loan_id, equipment_id, student_name,
                      loan_date, return_date):
            self.__loan_id = loan_id
            self.__equipment_id = equipment_id
            self.__student_name = student_name
            self.__loan_date = loan_date
            self.__return_date = return_date
            self.__returned = False

            self.set_student_name(student_name)

         def get_loan_id(self):
            return self.__loan_id
         
         def get_equipment_id(self):
              return self.__equipment_id

         def get_student_name(self):
              return self.__student_name

         def get_loan_date(self):
              return self.__loan_date

         def get_return_date(self):
              return self.__return_date

         def get_returned(self):
              return self.__returned

         def set_student_name(self, student_name):
              if not student_name:
                  raise ValueError("Student name cannot be empty.")
              self.__student_name = student_name

         def mark_returned(self):
              self.__returned = True

         def get_info(self):
                return {
                    "Loan ID": self.__loan_id,
                    "Equipment ID": self.__equipment_id,
                    "Student Name": self.__student_name,
                    "Loan Date": self.__loan_date,
                    "Return Date": self.__return_date,
                    "Returned": self.__returned
                } 