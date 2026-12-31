
# Financial Transaction Validator
## Manual Testing Report

**Project:** de-python
**Program:** transaction_validator.py
**Testing Type:** Manual Testing

---------------------------------------------------------------------
| Test Case | Input | Expected Result | Actual Result | Status |
----------------------------------------------------------------------
| TC01 | 5500, 1000  |      Failed     | Minimum balance required      | PASS | 
| TC02 | 1000, 1500  |      Failed     | Insufficient balance          | PASS |
| TC03 | 10000, 2000 | Transaction sucessful | Transaction sucessful   | PASS |
| TC04 | 10000, 0    | Failed          | Invalid Transaction amount    | PASS |
| TC05 | 10000, -500 | Failed          | Invalid Transaction amount    | PASS |
| TC06 | hello, -    | Error           | Please Enter a Valid Number   | PASS |
| TC07 | 10000, 4500 | Successful      | Transaction successful        | PASS |

**Summary:** 7 test cases executed.

**Note:** Replace the example actual results and statuses with what you really observed.


## Test Execution Evidence

### T01 - Minimum balance required 
![T01](screenshots/test01.png)

### TC02 - Insufficient balance
![T02](screenshots/test02.png)

### TC03 - Transaction sucessful
![T03](screenshots/test03.png)

### TC04 - Invalid Transaction amount
![T04](screenshots/test04.png)

### TC05 - Invalid Transaction amount
![T05](screenshots/test05.png)

### TC06 - Please Enter a Valid Number
![T06](screenshots/test06.png)

### TC07 - Transaction successful
![T07](screenshots/test07.png)

