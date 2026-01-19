GAME_CONFIG = {
    "title": "Remote Escape Room: System Recovery Protocol",
    "intro": {
        "title": "System Recovery Protocol",
        "story": """
> "A critical system failure has locked down essential financial databases. The recovery protocol requires solving a series of logic puzzles across four stages.
>
> Each team member holds partial information. Only by collaborating can you derive the final recovery code.
>
> Your mission: Restore system access within 60 minutes."
        """
    },
    "stages": [
        {
            "id": 1,
            "title": "Stage 1: The Logic Matrix",
            "description": "Determine Department Values and Access Order using algebra.\n\nSYSTEM ALERT: \"Enter the System Values in Access Order (e.g. 1234).\"",
            "code": "2496",
            "hints": [
                "Clue 1: Determine the order first. Vendor is 1st. Use deductions to find the rest.",
                "Clue 2: Algebra Help: Sum=21, Payroll = 3 * Vendor. Try solving for Vendor first.",
                "Clue 3: Vendor is 2. Now calculate the rest: IT=V+2, Compliance=9."
            ]
        },
        {
            "id": 2,
            "title": "Stage 2: The Variable Cipher",
            "description": "Decrypt the password using the Stage 1 values as shift keys.\n\nSYSTEM ALERT: \"Enter the Decrypted Password.\"",
            "code": "LIEN",
            "hints": [
                "Clue 1: Start with the fragment 'HVEJ'. Rose says to reverse it first.",
                "Clue 2: Shift each letter forward by the Stage 1 value of the corresponding department (V->I->C->P).",
                "Clue 3: The first letter 'J' shifts by Vendor Value (2) to become 'L'. Apply this to the rest."
            ]
        },
        {
            "id": 3,
            "title": "Stage 3: The Deep Audit",
            "description": "Identify invalid entries in each ledger.\n\nSYSTEM ALERT: \"Enter the count of invalid entries for Payroll, Vendor, and Expense (e.g. 321).\"",
            "code": "422",
            "hints": [
                "Clue 1 (Payroll): Look at Janice's log. 4120 Pass, 4125 Fail, 4090 Fail. The rule is very strict.",
                "Clue 2 (Vendor): Multiples of 25 only. Does 65 or 15 fit the pattern?",
                "Clue 3 (Expense): The limit is hard at 820. 820 passes, but 821 fails. Count carefully."
            ]
        },
        {
            "id": 4,
            "title": "Stage 4: The Weighted Checksum",
            "description": "Calculate the final code using the formula.\n\nSYSTEM ALERT: \"Formula: (Payroll Value x Payroll Errors) + (Vendor Value x Vendor Errors) + (Compliance Value x Expense Errors) - IT Value\"",
            "code": "42",
            "hints": [
                "Clue 1: Verify your Error Counts. Payroll should have 4 errors. Vendor and Expense have 2 each.",
                "Clue 2: Formula: (PayVal * PayErr) + (VenVal * VenErr) + (CompVal * ExpErr) - ITVal.",
                "Clue 3: The calculation is (6*4) + (2*2) + (9*2) - 4."
            ]
        }
    ],
    "success": {
        "title": "System Recovered",
        "message": "> \"System integrity restored. All databases are now accessible. Incident response successful.\""
    }
}
