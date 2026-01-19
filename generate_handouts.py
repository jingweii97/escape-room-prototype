from fpdf import FPDF
import os

# Create instructions directory
if not os.path.exists("instructions"):
    os.makedirs("instructions")

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Remote Escape Room: System Recovery Protocol', 0, 1, 'C')
        self.ln(5)

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 12)
        self.set_fill_color(200, 220, 255)
        self.cell(0, 6, title, 0, 1, 'L', 1)
        self.ln(4)

    def chapter_body(self, body, mission_note=None):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 5, body)
        self.ln(2)
        if mission_note:
            self.set_font('Courier', 'B', 10)
            self.set_text_color(200, 0, 0)
            self.multi_cell(0, 5, f"[MISSION CONSOLE]: {mission_note}")
            self.set_text_color(0, 0, 0)
        self.ln()

data = {
    "Sin Kee": {
        "Role": "Finance (Payroll)",
        "Stage 1": """Logic Clues:
* The Payroll Department was accessed *after* the Vendor Department.
* Value Logic: The Payroll Department's System Value is exactly *3 times* the Vendor Department's Value.""",
        "Stage 2": """Your Fragment: H V E J
(Note: This is the raw encrypted string. Wait for other players to provide the decryption key and method.)""",
        "Stage 3": """PAYROLL LEDGER (Pending Audit):
1. ID #4401: $4,120
2. ID #4402: $4,125
3. ID #4403: $4,105
4. ID #4404: $4,120
5. ID #4405: $4,090
6. ID #4406: $4,120
7. ID #4407: $4,130
8. ID #4408: $4,120""",
        "Stage 4": """Your Constraint:
You hold the **Payroll Error Count** needed for the final formula."""
    },
    "Rose": {
        "Role": "IT (Vendor Logs)",
        "Stage 1": """Logic Clues:
* The Compliance Department was accessed *third*.
* Value Logic: The IT Department's Value is equal to (Vendor Value + 2).""",
        "Stage 2": """Your Instruction:
"Step 1: Reverse the sequence of letters provided by Finance." """,
        "Stage 3": """VENDOR LEDGER (Pending Audit):
1. Inv #901: $12,200
2. Inv #902: $12,225
3. Inv #903: $12,250
4. Inv #904: $12,265
5. Inv #905: $12,275
6. Inv #906: $12,300
7. Inv #907: $12,315
8. Inv #908: $12,350""",
        "Stage 4": """Your Constraint:
You hold the **Vendor Error Count** needed for the final formula."""
    },
    "Jenifer": {
        "Role": "Compliance (Expense Logs)",
        "Stage 1": """Logic Clues:
* The Payroll Department was accessed *last*.
* Value Logic: The Compliance Department's System Value is 9.""",
        "Stage 2": """Your Instruction:
"Step 2: Shift the letters forward based on the Department Values you derived in Stage 1."
* 1st Letter: Shift by Vendor Value
* 2nd Letter: Shift by IT Value
* 3rd Letter: Shift by Compliance Value
* 4th Letter: Shift by Payroll Value""",
        "Stage 3": """EXPENSE LEDGER (Pending Audit):
1. Claim #A1: $780
2. Claim #A2: $820
3. Claim #A3: $810
4. Claim #A4: $822
5. Claim #A5: $800
6. Claim #A6: $820
7. Claim #A7: $825
8. Claim #A8: $815""",
        "Stage 4": """Your Constraint:
You hold the **Expense Error Count** needed for the final formula."""
    },
    "Janice": {
        "Role": "Security (Master Rules)",
        "Stage 1": """Logic Clues:
* The Vendor Department was accessed *first*.
* Value Logic: The sum of ALL Department Values is exactly 21.""",
        "Stage 2": """Context Hint:
"The result is a financial term. It is a legal claim on assets to satisfy a debt." """,
        "Stage 3": """SYSTEM REFERENCE LOG (Use these examples to find the rules):
* Payroll: 4120 (PASS), 4125 (FAIL), 4090 (FAIL), 4140 (FAIL).
* Vendor: 12200 (PASS), 12225 (PASS), 12250 (PASS), 12260 (FAIL), 12275 (PASS).
* Expense: 800 (PASS), 815 (PASS), 820 (PASS), 821 (FAIL), 830 (FAIL).""",
        "Stage 4": """Your Constraint:
To generate the Final Code, the team must calculate the Weighted Error Score:
1. (Payroll Value * Payroll Invalid Count)
2. + (Vendor Value * Vendor Invalid Count)
3. + (Compliance Value * Expense Invalid Count)
4. - (IT Value)"""
    }
}

for player, content in data.items():
    pdf = PDF()
    pdf.add_page()
    
    # Title showing Player Name and Role
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, f"{player} - {content['Role']}", 0, 1, 'C')
    pdf.ln(10)
    
    # Disclaimer
    pdf.set_font('Arial', 'I', 10)
    pdf.multi_cell(0, 5, "CONFIDENTIAL: DO NOT SHARE THIS FILE DIRECTLY WITH OTHER PLAYERS. VERBAL REPORTING ONLY.")
    pdf.ln(10)

    # Stages
    pdf.chapter_title("Stage 1: The Logic Matrix")
    pdf.chapter_body(content["Stage 1"])
    
    pdf.chapter_title("Stage 2: The Variable Cipher")
    pdf.chapter_body(content["Stage 2"])
    
    pdf.chapter_title("Stage 3: The Deep Audit")
    pdf.chapter_body(content["Stage 3"])
    
    pdf.chapter_title("Stage 4: The Weighted Checksum")
    pdf.chapter_body(content["Stage 4"])
    
    filename = f"instructions/{player}.pdf"
    pdf.output(filename)
    print(f"Generated {filename}")

print("All handouts generated successfully.")
