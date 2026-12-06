TEST PLAN
Lab Equipment Loan Management System

The following tests were carried out to confirm that the system functions correctly. The tests include normal, boundary and invalid data.

|Test NO.| Type | Input | Expected result | Actual result | Pass/Fail |
| --- | --- | --- | --- | --- | --- |
| 1. | Normal | Add equipment(P001, | "Equipment has been  | "Equipment has been  | Pass |
|    |        | Epson Projector,    | added successfully." | added successfully." |      | 
|    |        | HDMI)               | Details displayed    | Details displayed    |      |
| 2. | Invalid | Add equipment with | "Equipment ID already | "Equipment ID already |  Pass |
|    |         | existing ID(P001)  | exists."              | exists."              |       |
| 3. | Invalid | Add equipment with | "Equipment ID and name | "Equipment ID and name |   Pass |
|    |         | empty ID and name  | cannot be empty."      | cannot be empty."      |        |
| 4. | Normal | Search for         | Searched equipment | Searched equipment | Pass |
|    |        | equipment ID(P001) | details displayed. | details displayed. |      |
| 5. | Invalid | Search for          | "Equipment ID not found." | "Equipment ID not found." | Pass |
|    |         | equipment with ID   |                           |                           |      |
|    |         | that is nonexistent |                           |                           |      |
| 6. | Normal | Loan equipment     | "Equipment has been   | "Equipment has been   | Pass |
|    |        | available(P001,    | loaned successfully." | loaned successfully." |      |
|    |        | Siham Abdi, return | Equipment and loan    | Equipment and loan    |      |
|    |        | on 12-12-2026)     | details displayed     | details displayed     |      |
| 7. | Boundary | Enter return date  | "Return date must be | "Return date must be | Pass |
|    |          | as today's date    | after today's date." | after today's date." |      |
| 8. | Invalid | Loan equipment  | "This equipment is       | "This equipment is       | Pass |
|    |         | already on loan | already on loan."        | already on loan."        |      |
| 9. | Normal  | Return equipment  | "Equipment has been      | "Equipment has been      | Pass |
|    |         |                   | successfully returned."  | successfully returned."  |      |
| 10. | Invalid | Return equipment   | "Equipment has already   | "Equipment has already | Pass |
|     |         | already returned   | been returned."          | been returned."        |      |
| 11. | Normal  | View all loans | Shows all equipment     | Shows all equipment    | Pass |
|     |         |                | loan records, including | loan records including |      |
|     |         |                | returned loans          | returned loans         |      |
| 12. | Normal  | View all equipment | Shows all registered equipment | Shows all registered equipment | Pass |
|     |         |                    | including availability         | including availability         |      |
|     |         |                    | status                         | status                         |      |
| 13. | Normal  | Update equipment | "Equipment name has been | "Equipment name has been | Pass |
|     |         |                  | updated."                | updated."                |      |
| 14. | Normal  | Exit program after | "Saving 2 items         | "Saving 2 items         | Pass |
|     |         | after adding       | Equipment data has been | Equipment data has been |      |
|     |         | equipment and      | saved."                 | saved."                 |      |
|     |         | creating a loan    | "Saving loan records    | "Saving loan records    | Pass |
|     |         |                    | Loan data has been      |  Loan data has been     |      |
|     |         |                    | saved."                 |  saved."                |      |
| 15. | Normal  | Remove equipment | "Equipment has been | "Equipment has been | Pass |
|     |         |                  | removed."           | removed."           |      |
| 16. | Boundary | Add Arduino Kit | "Equipment has been  | "Equipment has been  | Pass |
|     |          | with component  | added successfully". | added successfully." |      |
|     |          | count 0         | Component count is   | Component count is |      |
|     |          |                 | displayed as 0       | displayed as 0     |      |
                                 