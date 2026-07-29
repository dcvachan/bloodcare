# Algorithm and Decision Tree - blood care+

## 1. Blood Donor Matching Algorithm
This is the core algorithm used to find compatible donors for an emergency blood request.

### Step-by-Step Logic:
1.  **Input:** Patient's blood group ($BG_{req}$) and location ($L$).
2.  **Lookup:** Access the `RECEIVE_COMPATIBILITY` table to identify all donor groups ($BG_{donor}$) that can provide blood to $BG_{req}$.
3.  **Database Query:**
    *   Filter the `users` table where `blood_group` is in the compatible list.
    *   Filter for `is_available = TRUE`.
    *   (Optional) Filter by `location = L`.
4.  **Ranking:** Sort results by registration date (newest first).
5.  **Output:** A list of matching donors with contact details (visible to admins only).

---

## 2. Decision Tree: Blood Compatibility
This decision tree determines if a donor can give blood to a specific recipient.

```mermaid
graph TD
    Start([Check Recipient Blood Group]) --> O_Neg{Is Recipient O-?}
    O_Neg -- Yes --> Only_ONeg[Can only receive from O-]
    O_Neg -- No --> O_Pos{Is Recipient O+?}
    
    O_Pos -- Yes --> O_Types[Can receive from O+, O-]
    O_Pos -- No --> A_Neg{Is Recipient A-?}
    
    A_Neg -- Yes --> A_Types_Neg[Can receive from A-, O-]
    A_Neg -- No --> A_Pos{Is Recipient A+?}
    
    A_Pos -- Yes --> A_Types_Pos[Can receive from A+, A-, O+, O-]
    A_Pos -- No --> AB_Pos{Is Recipient AB+?}
    
    AB_Pos -- Yes --> Universal[Universal Recipient: Can receive from ANY group]
    AB_Pos -- No --> Other[Follow specific B or AB- rules]
```

---

## 3. Decision Tree: Hospital Approval Workflow
This tree governs how a hospital account is activated in the system.

```mermaid
graph TD
    Start([Hospital Registers]) --> Submit[Details saved as 'pending']
    Submit --> Superadmin[Superadmin Reviews License]
    Superadmin --> Valid{Is License Valid?}
    
    Valid -- Yes --> Approve[Update status to 'approved']
    Approve --> Access[Hospital can login and see donor data]
    
    Valid -- No --> Reject[Update status to 'rejected']
    Reject --> Denied[Hospital cannot login]
```

---

## 4. Decision Tree: Public vs. Admin Data Masking
This logic ensures data privacy.

```mermaid
graph TD
    Request([User views Dashboard]) --> Auth{Is User Logged in as Admin?}
    
    Auth -- No --> Mask[Replace phone numbers with 'Login to View']
    Mask --> Display[Show limited details to public]
    
    Auth -- Yes --> Unmask[Fetch full phone numbers from DB]
    Unmask --> Call[Provide clickable 'Call Donor' buttons]
```
