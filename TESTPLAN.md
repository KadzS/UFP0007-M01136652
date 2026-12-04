TEST PLAN
Lab Equipment Loan Mangement System

The following tests were carried out to confirm that the sysytem functions correctly. The tests include normal, boundary and invalid data.

Test NO.|  Type   |       Input       |   Expected reasult     |     Actual result      | Pass/Fail
1.      | Normal  |Add equipment      |HP Study Laptop has been|HP Study Laptop has been|   Pass
        |         |                   |added successfully.     |added succesfully.      |
2.      | Invalid |Add equipment with |Equipment ID already    |Equipment ID already    |   Pass
        |         |existing ID        |exists.                 |exists.                 |
3.      | Invalid |Add equipmnet with |Equipment ID name cannot|Equipment ID name cannot|   Pass
        |         |an empty name      |be empty.               |be empty.               |   
4.      | Normal  |Search for         |Searched equipment      |Searched equipment      |   Pass
        |         |equipment ID       |details dispalyed.      |details displayed.      |
5.      | Invalid |Search for         |Equipment ID not found. |Equipment ID not found. |   Pass
        |         |equipment with ID  |                        |                        |
        |         |that is nonexistent|                        |                        | 
6.      | Normal  |Loan equipment     |Equipment has been      |Equipment has been      |   Pass
        |         |available          |loaned successfully.    |loaned successfully.    |  
7.      | Boundary|Enter return date  |Return date must be     |Return date must be     |   Pass
        |         |as today's date    |after today's date.     |after today's date.     |
8.      | Invalid |Loan equipment     |This equipment is       |This equipment is       |   Pass
        |         |already on loan    |already on loan.        |already on loan.        |
9.      | Normal  |Return equipment   |Equipment has been      |Equipment has been      |   Pass
        |         |                   |successfully returned.  |successfully returned.  |
10.     | Invalid |Return equipment   |Equipment has already   |Equipment has already   |   Pass
        |         |already returned   |been returned.          |been retruned.          |
11.     | Normal  |View all loans     |Shows all equipments on |Shows all equipments on |   Pass
        |         |                   |loan and their details  |loan and their details  | 
12.     | Normal  |View all equipment |Show all equipment      |Shows all equipment     |   Pass
        |         |                   |registered in the system|registerd in the system |
13.     | Normal  |Update equipment   |Equipment name has been |Equipment name has been |   Pass
        |         |                   |updated.                |updated.                |
14.     | Normal  |Exit progarm after |Savind 2 items.Equipment|Saving 2 items.Equipment|   Pass
        |         |adding equipment   |data has been saved.    |data has been saved.    |
        |         |and loan           |Savign 2 loans.Loan data|Savinn 2 loans.Loan data|   Pass
        |         |                   |data has been saved.    |data has been saved.    |
15.     | Normal  |Remove equipment   |Equipment has been      |Equipment has been      |   Pass
        |         |                   |removed.                |removed.                |
16.     | Boundary|Load system when   |Saving 1 item.Equipment |Saving 1 item. Equipment|   Pass
        |         |equipment csv has  |data has been saved.    |data has been saved.    |
        |         |only one equipment |                        |                        |
        |         |record             |                        |                        |
                                 