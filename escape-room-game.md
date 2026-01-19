# Remote Escape Room: System Recovery Protocol (60-Minute "Weighted" Edition)

* **Duration:** 60 Minutes
* **Difficulty:** Hard (Logic Grid, High Data Volume, Weighted Calculation)
* **Win Condition Code:** `42`

---

## 🧩 Stage 1: The Logic Matrix
**Goal:** Determine Department Values using algebra.
**Key:** Vendor=2, IT=4, Compliance=9, Payroll=6.

## 🔐 Stage 2: The Variable Cipher
**Goal:** Decrypt password using Stage 1 values as shift keys.
**Key:** `LIEN` (Fragment `HVEJ` shifted by 2,4,9,6).

## 📉 Stage 3: The Deep Audit (High Volume)
**Goal:** Deduce rules and find invalid entries in 24 rows of data.

**The Rules (Deduced from Janice's Log):**
* **Payroll:** Must be exactly 4120 (no other value accepted).
* **Vendor:** Must be a multiple of 25 (ends in 00, 25, 50, 75).
* **Expense:** Must be 820 or less.

**The Solutions:**
* **Sin Kee (Payroll):** Found **4** Invalid Entries (#4402, #4403, #4405, #4407).
* **Rose (Vendor):** Found **2** Invalid Entries (#904, #907).
* **Jenifer (Expense):** Found **2** Invalid Entries (#A4, #A7).

## 🛡️ Stage 4: The Weighted Checksum
**Goal:** Calculate the final code using specific data points from all stages.

**The Formula:**
`Code = (Payroll Value x Payroll Errors) + (Vendor Value x Vendor Errors) + (Compliance Value x Expense Errors) - (IT Value)`

**Calculation:**
* (6 * 4) + (2 * 2) + (9 * 2) - 4
* 24 + 4 + 18 - 4
* **Final Answer: 42**

# Remote Escape Room: System Recovery Protocol
**ROLE: SIN KEE (FINANCE)**
*CONFIDENTIAL: DO NOT SHARE THIS FILE DIRECTLY. VERBAL REPORTING ONLY.*

---

## 🛑 Stage 1: Access Order
*Your goal is to determine the sequence and numerical value of every department.*

**Your Logic Clues:**
* The Payroll Department was accessed **after** the Vendor Department.
* **Value Logic:** The Payroll Department's System Value is exactly **3 times** the Vendor Department's Value.

---

## 🔐 Stage 2: Password Reset
*Your goal is to provide the raw data for the password decryption.*

**Your Fragment:**
`H  V  E  J`

*(Note: This is the raw encrypted string. Wait for other players to provide the decryption key and method.)*

---

## 📉 Stage 3: Data Validation
*Your goal is to identify invalid entries based on the Master Rules (held by Security).*

**PAYROLL LEDGER (Pending Audit):**
1.  ID #4401: **$4,120**
2.  ID #4402: **$4,125**
3.  ID #4403: **$4,105**
4.  ID #4404: **$4,120**
5.  ID #4405: **$4,090**
6.  ID #4406: **$4,120**
7.  ID #4407: **$4,130**
8.  ID #4408: **$4,120**

---

## 🛡️ Stage 4: Final Override
*Wait for the team to reach this stage.*

**Your Constraint:**
You hold the **Payroll Error Count** needed for the final formula.

# Remote Escape Room: System Recovery Protocol
**ROLE: ROSE (IT)**
*CONFIDENTIAL: DO NOT SHARE THIS FILE DIRECTLY. VERBAL REPORTING ONLY.*

---

## 🛑 Stage 1: Access Order
*Your goal is to determine the sequence and numerical value of every department.*

**Your Logic Clues:**
* The Compliance Department was accessed **third**.
* **Value Logic:** The IT Department's Value is equal to **(Vendor Value + 2)**.

---

## 🔐 Stage 2: Password Reset
*Your goal is to provide the first processing step for the password.*

**Your Instruction:**
"Step 1: **Reverse** the sequence of letters provided by Finance."

---

## 📉 Stage 3: Data Validation
*Your goal is to identify invalid entries based on the Master Rules (held by Security).*

**VENDOR LEDGER (Pending Audit):**
1.  Inv #901: **$12,200**
2.  Inv #902: **$12,225**
3.  Inv #903: **$12,250**
4.  Inv #904: **$12,265**
5.  Inv #905: **$12,275**
6.  Inv #906: **$12,300**
7.  Inv #907: **$12,315**
8.  Inv #908: **$12,350**

---

## 🛡️ Stage 4: Final Override
*Wait for the team to reach this stage.*

**Your Constraint:**
You hold the **Vendor Error Count** needed for the final formula.

# Remote Escape Room: System Recovery Protocol
**ROLE: JENIFER (COMPLIANCE)**
*CONFIDENTIAL: DO NOT SHARE THIS FILE DIRECTLY. VERBAL REPORTING ONLY.*

---

## 🛑 Stage 1: Access Order
*Your goal is to determine the sequence and numerical value of every department.*

**Your Logic Clues:**
* The Payroll Department was accessed **last**.
* **Value Logic:** The Compliance Department's System Value is **9**.

---

## 🔐 Stage 2: Password Reset
*Your goal is to provide the final processing step for the password.*

**Your Instruction:**
"Step 2: Shift the letters forward based on the **Department Values** you derived in Stage 1."

* **1st Letter:** Shift forward by **Vendor** Value.
* **2nd Letter:** Shift forward by **IT** Value.
* **3rd Letter:** Shift forward by **Compliance** Value.
* **4th Letter:** Shift forward by **Payroll** Value.

*(Example: If Value is 1, A becomes B. If Value is 2, A becomes C.)*

---

## 📉 Stage 3: Data Validation
*Your goal is to identify invalid entries based on the Master Rules (held by Security).*

**EXPENSE LEDGER (Pending Audit):**
1.  Claim #A1: **$780**
2.  Claim #A2: **$820**
3.  Claim #A3: **$810**
4.  Claim #A4: **$822**
5.  Claim #A5: **$800**
6.  Claim #A6: **$820**
7.  Claim #A7: **$825**
8.  Claim #A8: **$815**

---

## 🛡️ Stage 4: Final Override
*Wait for the team to reach this stage.*

**Your Constraint:**
You hold the **Expense Error Count** needed for the final formula.

# Remote Escape Room: System Recovery Protocol
**ROLE: JANICE (SECURITY)**
*CONFIDENTIAL: DO NOT SHARE THIS FILE DIRECTLY. VERBAL REPORTING ONLY.*

---

## 🛑 Stage 1: Access Order
*Your goal is to determine the sequence and numerical value of every department.*

**Your Logic Clues:**
* The Vendor Department was accessed **first**.
* **Value Logic:** The sum of ALL Department Values is exactly **21**.

---

## 🔐 Stage 2: Password Reset
*Your goal is to provide context to verify the password.*

**Context Hint:**
"The result is a financial term. It is a legal claim on assets to satisfy a debt."

---

## 📉 Stage 3: Data Validation
*Your goal is to DEDUCE the validation rules using these logs and guide your team.*

**SYSTEM REFERENCE LOG (Use these examples to find the rules):**
* **Payroll Check:**
    * Entry `4120`: **PASS**
    * Entry `4125`: **FAIL**
    * Entry `4090`: **FAIL**
    * Entry `4140`: **FAIL**
* **Vendor Check:**
    * Entry `12200`: **PASS**
    * Entry `12225`: **PASS**
    * Entry `12250`: **PASS**
    * Entry `12260`: **FAIL**
    * Entry `12275`: **PASS**
* **Expense Check:**
    * Entry `800`: **PASS**
    * Entry `815`: **PASS**
    * Entry `820`: **PASS**
    * Entry `821`: **FAIL**
    * Entry `830`: **FAIL**

---

## 🛡️ Stage 4: Final Override
*You hold the Master Formula.*

**Your Constraint:**
To generate the Final Code, the team must calculate the **Weighted Error Score**:

1. Multiply **Payroll Value** (Stage 1) by **Payroll Invalid Count** (Stage 3).
2. Multiply **Vendor Value** (Stage 1) by **Vendor Invalid Count** (Stage 3).
3. Multiply **Compliance Value** (Stage 1) by **Expense Invalid Count** (Stage 3).
4. **Add** the three results together.
5. **Subtract** the **IT Value** (Stage 1).

**FINAL CODE = [RESULT]**