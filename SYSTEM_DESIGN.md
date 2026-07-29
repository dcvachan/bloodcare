# System Design (Functional Design) - blood care+

## 1. Introduction
System Design is the process of defining the architecture, components, modules, interfaces, and data for a system to satisfy specified requirements. For **blood care+**, the design focuses on a modular, secure, and responsive architecture that ensures rapid communication between donors and medical institutions during emergencies.

---

## 2. Assumptions and Constraints
### 2.1 Assumptions
- The server (Flask) and database (MySQL) are hosted in an environment that allows concurrent HTTP connections.
- Users have access to modern web browsers with JavaScript enabled.
- Hospital administrators provide valid credentials and follow ethical guidelines for data access.

### 2.2 Constraints
- **Security Constraint:** Sensitive donor data must be protected via masking and JWT authentication.
- **Technical Constraint:** The system must run on the Python/Flask stack as per project specifications.
- **Data Constraint:** MySQL is the mandatory relational database for persistent storage.

---

## 3. Functional Decomposition

### 3.1 System Software Architecture
The system follows a **Modular Client-Server Architecture**. The backend is structured using **Flask Blueprints**, which separates logic into distinct modules (Public, Admin, Superadmin). This promotes high cohesion and low coupling.

```mermaid
graph TD
    subgraph "Presentation Layer (Client)"
        Browser[Web Browser]
        UI[HTML5 / CSS3 / Bootstrap / JS]
    end

    subgraph "Application Layer (Flask Server)"
        API[Flask Core Application]
        JWT[JWT Auth Middleware]
        
        subgraph "Logic Modules (Blueprints)"
            Public[Public Module: Registration/Requests]
            Admin[Admin Module: Matching/Management]
            Super[Superadmin Module: Approvals]
        end
    end

    subgraph "Data Layer"
        DB[(MySQL Database)]
    end

    Browser <--> UI
    UI <--> API
    API <--> JWT
    API --- Public
    API --- Admin
    API --- Super
    Public <--> DB
    Admin <--> DB
    Super <--> DB
```

### 3.2 System Technical Architecture
- **Presentation Layer:** HTML5, CSS3 (Bootstrap 5.3), and Vanilla JavaScript for dynamic DOM updates.
- **Application Layer:** Python Flask REST API handling business logic, authentication, and routing.
- **Data Layer:** MySQL database for storing donor profiles, blood requests, and user credentials.

### 3.3 System Hardware Architecture
- **Web Server:** A machine (local or cloud) running Python 3.8+ and Flask.
- **Database Server:** MySQL server (often part of XAMPP/WAMP during development).
- **Client Devices:** PCs, Tablets, or Smartphones with internet access.

### 3.4 External Interfaces
- **Web Browser Interface:** The primary interface for all user interactions.
- **Database Interface:** The `mysql-connector-python` bridge between the Flask app and MySQL server.

---

## 4. Data Flow Analysis (DFD)

### 4.1 Introduction to DFD
A **Data Flow Diagram (DFD)** is a visual representation of the "flow" of data through an information system. It maps out the path that data takes from its source, through various processing steps, to its final destination or storage. In the context of **blood care+**, DFDs help us understand how donor information, blood requests, and administrative actions move between the web interface and the underlying database.

### 4.2 DFD Symbols and Notation
The following symbols are used in our diagrams to represent different components of the system:

| Symbol | Name | Description |
| :--- | :--- | :--- |
| **Process** | **Process** | Represents a function or transformation where data is manipulated (e.g., "Validation Process"). Usually shown as a circle or rounded rectangle. |
| **External Entity** | **External Entity** | Represents an outside source or destination of data, such as a User or an Admin. Shown as a square or rectangle. |
| **Data Store** | **Data Store** | Represents data at rest, such as a MySQL database table. Shown as an open-ended rectangle or two parallel lines. |
| **Data Flow** | **Data Flow** | Represents the direction and path of data movement between other components. Shown as a directed arrow. |

---

### 4.3 Context Flow Diagram (CFD / DFD Level 0)
The Context Flow Diagram (DFD Level 0) provides a high-level overview, showing the entire system as a single process and its interaction with external entities.

```mermaid
graph TD
    User((Public User/Donor)) -- Register/Request --> System[blood care+ System]
    System -- Confirmation/Active Requests --> User
    Hospital((Hospital Admin)) -- Login/Manage --> System
    System -- Unmasked Data/Matching Results --> Hospital
    Superadmin((Superadmin)) -- Approve/Reject --> System
    System -- Pending Applications --> Superadmin
```

### 4.4 Detailed Data Flow Diagrams (Level 1 & 2)
Following the high-level context, we break down the system into more detailed levels to show internal processing logic.

#### DFD Level 1: System Overview
```mermaid
graph LR
    U((User)) --> P1[Register/Request Process]
    P1 --> D1[(Users/Requests DB)]
    
    H((Hospital Admin)) --> P2[Auth/Management Process]
    P2 <--> D1
    P2 <--> D2[(Admins DB)]
    
    S((Superadmin)) --> P3[Verification Process]
    P3 <--> D2
```

#### DFD Level 2: Blood Request & Matching Process
```mermaid
graph TD
    Req((Request Data)) --> V[Validation Process]
    V --> S[Store Request in DB]
    S --> M[Matching Engine]
    M --> D[(Donors Table)]
    D --> R[Result: List of Compatible Donors]
    R --> A[Admin Dashboard View]
```

---

## 5. Description of Components

### 5.1 Public Module (Frontend & Backend)
- **Functional Component:** Handles donor registration and emergency blood requests.
- **Logic:** Implements client-side regex validation and server-side rate limiting.

### 5.2 Authentication & Security Component
- **Functional Component:** Manages JWT token generation, password hashing (PBKDF2), and session persistence.
- **Logic:** Verifies user credentials and approval status before granting access to sensitive routes.

### 5.3 Hospital Admin Dashboard
- **Functional Component:** Provides tools for hospitals to view real-time blood needs and contact donors.
- **Logic:** Decrypts/Unmasks donor phone numbers and provides "one-click" fulfillment buttons.

### 5.4 Superadmin Approval Workflow
- **Functional Component:** A gatekeeper module for the platform.
- **Logic:** Manages the state of hospital accounts (Pending -> Approved/Rejected).

### 5.5 Database Controller
- **Functional Component:** A centralized extension for handling MySQL connections and query execution.
- **Logic:** Ensures connection pooling and safe query execution using parameterized inputs to prevent SQL injection.

---

## 6. UML Diagrams (Object-Oriented Design)

### 6.1 Introduction to Use Case Diagram
A **Use Case Diagram** is a behavioral UML diagram that describes the set of actions (use cases) that a system should or can perform in collaboration with one or more external users (actors). It provides a high-level view of the system's requirements and functions from the user's perspective, focusing on "what" the system does rather than "how" it does it.

In the **blood care+** system, the Use Case Diagram highlights the core functionalities provided to Donors, Hospital Administrators, and Superadmins, illustrating the boundaries of the system and the relationships between actors and various tasks.

### 6.2 Use Case Diagram
The diagram below defines the interactions between the system's external actors and the primary functional requirements of the application.

```mermaid
graph LR
    subgraph "blood care+ System"
        direction TB
        UC1([Register as Donor])
        UC2([Post Emergency Request])
        UC3([View Public Requests])
        UC4([Login / Authenticate])
        UC5([Search & Match Donors])
        UC6([Manage Blood Requests])
        UC7([Approve/Reject Hospitals])
        UC8([View System Stats])
    end

    Donor((Donor / Public)) --- UC1
    Donor --- UC2
    Donor --- UC3

    Hospital((Hospital Admin)) --- UC4
    Hospital --- UC5
    Hospital --- UC6
    Hospital --- UC3

    Superadmin((Superadmin)) --- UC4
    Superadmin --- UC7
    Superadmin --- UC8
```

### 6.3 Use Case Description and Actor Roles
The Use Case Diagram for **blood care+** involves three primary actors, each with specific responsibilities and access levels:

#### 1. Donor / Public (Guest Users)
*   **Register as Donor:** Allows any individual to sign up and provide their blood group, location, and contact details to be added to the donor database.
*   **Post Emergency Request:** Enables users to submit an urgent request for blood, specifying the patient details and required blood group.
*   **View Public Requests:** Provides a public view of current blood needs to encourage donation.

#### 2. Hospital Admin (Authorized Users)
*   **Login / Authenticate:** A secure gateway to ensure only verified hospital staff can access sensitive donor contact information.
*   **Search & Match Donors:** The primary technical feature that uses a compatibility algorithm to find valid donors from the system's database.
*   **Manage Blood Requests:** Allows hospitals to track, update, or mark requests as "fulfilled" once a donor is found.

#### 3. Superadmin (System Manager)
*   **Approve/Reject Hospitals:** A critical security feature where the Superadmin verifies the credentials of a hospital before they can use the matching tools.
*   **View System Stats:** Monitors the overall health of the platform, including the total number of donors and successful match rates.

---

## 7. Algorithms and Decision Trees

### 7.1 Blood Donor Matching Algorithm
This is the core algorithm used to find compatible donors for an emergency blood request.

**Step-by-Step Logic:**
1.  **Input:** Patient's blood group ($BG_{req}$) and location ($L$).
2.  **Lookup:** Access the `RECEIVE_COMPATIBILITY` table to identify all donor groups ($BG_{donor}$) that can provide blood to $BG_{req}$.
3.  **Database Query:**
    *   Filter the `users` table where `blood_group` is in the compatible list.
    *   Filter for `is_available = TRUE`.
4.  **Ranking:** Sort results by registration date (newest first).
5.  **Output:** A list of matching donors with contact details (visible to admins only).

### 7.2 Decision Tree: Blood Compatibility
Determines if a donor can give blood to a specific recipient.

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
    
    AB_Pos -- Yes --> Universal[Universal Recipient]
    AB_Pos -- No --> Other[Follow specific B or AB- rules]
```

### 7.3 Decision Tree: Hospital Approval Workflow
Governs how a hospital account is activated in the system.

```mermaid
graph TD
    Start([Hospital Registers]) --> Submit[Details saved as 'pending']
    Submit --> Superadmin[Superadmin Reviews License]
    Superadmin --> Valid{Is License Valid?}
    
    Valid -- Yes --> Approve[Update status to 'approved']
    Approve --> Access[Hospital can login]
    
    Valid -- No --> Reject[Update status to 'rejected']
    Reject --> Denied[Hospital cannot login]
```

---

---

## 8. Database Modeling

### 8.1 Entity Relationship (ER) Diagram
An Entity Relationship Diagram (ERD) is a visual representation of different entities within a system and how they relate to each other. For **blood care+**, the ER diagram ensures that data consistency is maintained between donors (users), the requests they fulfill, and the hospitals (admins) that manage them.

#### Geometric shapes and their meaning in an E-R Diagram:
*   **Rectangle:** Represents Entity sets.
*   **Ellipses:** Attributes.
*   **Diamonds:** Relationship Set.
*   **Lines:** They link attributes to Entity Sets and Entity Sets to Relationship Set.
*   **Double Ellipses:** Multivalued Attributes.
*   **Dashed Ellipses:** Derived Attributes.
*   **Double Rectangles:** Weak Entity Sets.
*   **Double Lines:** Total participation of an entity in a relationship set.

#### ER diagram has three main components:
*   **Entity:** An entity is an object or component of data. An entity is represented as a rectangle in an ER diagram. **Weak Entity:** An entity that cannot be uniquely identified by its attributes and relies on the relationship with other entities is called a weak entity. The weak entity is represented by a double rectangle.
*   **Attribute:** An attribute describes the property of an entity. An attribute is represented as an Oval in an ER diagram.

#### There are four types of attributes:
*   **Key attribute:** A key attribute can uniquely identify an entity from an entity set. Key attribute is represented by oval same as other attributes however the text of key attribute is underlined.
*   **Composite attribute:** An attribute that is a combination of other attributes is known as a composite attribute.
*   **Multivalued attribute:** An attribute that can hold multiple values is known as a multivalued attribute. It is represented with double ovals in an ER Diagram.
*   **Derived attribute:** A derived attribute is one whose value is dynamic and derived from another attribute. It is represented by a dashed oval in an ER Diagram.

#### Relationship:
A relationship is represented by a diamond shape in the ER diagram, it shows the relationship among entities. There are four types of relationships:
*   **One-to-One Relationship:** When a single instance of an entity is associated with a single instance of another entity then it is called a one-to-one relationship.
*   **One to Many Relationships:** When a single instance of an entity is associated with more than one instance of another entity then it is called one to many relationships.
*   **Many-One Relationship:** When more than one instance of an entity is associated with a single instance of another entity then it is called a many-to-one relationship.
*   **Many to Many Relationships:** When more than one instance of an entity is associated with more than one instance of another entity then it is called many to many relationships.

---

### 8.2 ER Diagram Visualization
The following diagram illustrates the logical structure of the `bloodcare_db` database, following the classical Chen notation which uses rectangles for entities, diamonds for relationships, and ovals for attributes.

![ER Diagram (Chen Notation)](assets/er_diagram.png)

### 8.3 Detailed Entity & Attribute Breakdown

| Entity | Attributes | Description |
| :--- | :--- | :--- |
| **Admin** | `id` (PK), `organization_name`, `email`, `license_number`, `username`, `password_hash`, `role`, `approval_status`, `created_at` | Represents hospitals, blood banks, and superadmins who manage requests and verify donors. |
| **Donor (User)** | `id` (PK), `full_name`, `blood_group`, `phone_number`, `location`, `is_available`, `registration_date` | Individuals registered in the system who are willing to donate blood. |
| **Blood_Request** | `id` (PK), `patient_name`, `hospital_name`, `required_blood_group`, `units_needed`, `contact_number`, `status`, `request_date` | Urgent requests posted for blood requirements in specific hospitals. |

### 8.4 Relationships and Business Rules
Based on the ER modeling for the **blood care+** system, the following business rules and relationship constraints are enforced:

*   **Admin Registers/Manages Donors (1:N):** Admins oversee the database of donors, verifying their availability and unmasking contact details during emergencies.
*   **Admin Creates Blood Requests (1:N):** Hospital admins are the primary creators of blood requests, linking them to their respective organizations.
*   **Matching (M:N):** Many Donors can be matched to many Blood Requests based on compatible blood groups and geographic proximity.
*   **Data Integrity:** Primary keys (`id`) are auto-incremented to ensure unique identification for every record.
*   **Security:** Password hashes and JWT authentication protect Admin records from unauthorized access.

### 8.5 Legend
| Symbol | Meaning |
| :--- | :--- |
| **Rectangle** | Entity |
| **Oval** | Attribute |
| **Diamond** | Relationship |
| **Underlined** | Primary Key (PK) |
| **(FK)** | Foreign Key |
| **1** | One |
| **N** | Many |

---

---





