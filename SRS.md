# Software Requirements Specification (SRS) - blood care+

## 1. Introduction
The Software Requirements Specification (SRS) document provides a comprehensive description of the **blood care+** system. It outlines the project's scope, functional and non-functional requirements, and system constraints. The primary purpose of this document is to guide the development team and provide stakeholders with a clear understanding of the system's capabilities and operational environment.

---

## 2. Overall Description

### 2.1 Product Perspective
**blood care+** is a standalone, full-stack web application designed to bridge the gap between blood donors and recipients in the Kodagu district. It operates as a centralized platform connecting the public, healthcare institutions (hospitals), and administrative authorities. The system follows a client-server architecture with a RESTful API backend and a responsive frontend.

### 2.2 Product Functions
The core functions of the system include:
- **Donor Registration:** Allowing citizens to register their blood group and contact details.
- **Emergency Blood Requests:** Enabling users to post urgent blood requirements.
- **Intelligent Matching:** Automatically identifying compatible donors based on medical blood group compatibility.
- **Hospital Management:** Providing a secure portal for hospitals to access unmasked donor data for life-saving actions.
- **Administrative Oversight:** A superadmin system to verify and approve hospital registrations to ensure data security and legitimacy.

### 2.3 User Characteristics
The system caters to four primary user roles:
1.  **Donors (Public):** Individuals willing to donate blood. They require a simple interface for registration.
2.  **Recipients/Families (Public):** Users in urgent need of blood who post requests and view active listings.
3.  **Hospital Admins:** Authenticated healthcare professionals who manage blood requests and contact donors directly.
4.  **Superadmin:** The system owner who maintains the integrity of the platform by vetting hospital accounts.

### 2.4 General Constraints
- **Connectivity:** The system requires an active internet connection to synchronize data between the frontend and the MySQL database.
- **Browser Compatibility:** Optimized for modern web browsers (Chrome, Firefox, Edge, Safari).
- **Data Privacy:** Contact information of donors is masked for public users and only revealed to approved hospitals.
- **Geographic Scope:** Primary focus is currently on the Kodagu district region.

### 2.5 Assumptions
- Users have access to a device (PC or Smartphone) with a web browser.
- Hospitals registering on the platform are legitimate and have valid medical licenses.
- Donors provide accurate information during registration.

---

## 3. Special Requirements

### 3.1 Software Requirements
- **Operating System:** Windows, Linux, or macOS.
- **Backend:** Python 3.8+ with Flask Framework.
- **Database:** MySQL 8.0+ (managed via XAMPP/WAMP or standalone).
- **Frontend:** HTML5, CSS3, JavaScript (ES6), Bootstrap 5.3.
- **Libraries:** JWT (for auth), Werkzeug (for hashing), Flask-Limiter (for security).

### 3.2 Hardware Requirements
- **Server Side:** Minimum 4GB RAM, Dual-core processor, 500MB disk space.
- **Client Side:** Any device capable of running a modern web browser.

---

## 4. Functional Requirements

### 4.1 Module 1: Public Interface
- **FR 1.1:** The system shall allow users to register as donors by providing name, blood group, location, and phone number.
- **FR 1.2:** The system shall allow users to submit emergency blood requests.
- **FR 1.3:** The system shall display a public dashboard showing active blood requests with masked contact details.
- **FR 1.4:** The system shall provide a visual chart representing blood group availability.

### 4.2 Module 2: Hospital Admin (Secure)
- **FR 2.1:** The system shall allow hospitals to register for an account (pending superadmin approval).
- **FR 2.2:** The system shall provide JWT-based secure login for approved hospitals.
- **FR 2.3:** The system shall allow admins to view unmasked contact details of donors and requestors.
- **FR 2.4:** The system shall allow admins to mark blood requests as "fulfilled" once the need is met.
- **FR 2.5:** The system shall automatically suggest compatible donors for a specific request based on blood group compatibility rules.

### 4.3 Module 3: Superadmin Portal
- **FR 3.1:** The system shall allow the Superadmin to login using a master password.
- **FR 3.2:** The system shall display a list of pending hospital registrations.
- **FR 3.3:** The system shall allow the Superadmin to "Approve" or "Reject" hospital applications.

---

## 5. Design Constraints
- **UI Consistency:** Use the "Emergency Red" (#DC3545) as the primary brand color to signify urgency.
- **Security:** Passwords must be hashed using PBKDF2-SHA256. No plain-text passwords should exist in the database.
- **Statelessness:** Use JWT for session management to ensure the API remains stateless and scalable.
- **Responsive Design:** The interface must be mobile-first to accommodate hospital staff using handheld devices.

---

## 6. System Attributes
- **Availability:** The system should be accessible 24/7 to handle medical emergencies.
- **Security:** Multi-layer security including JWT authentication, rate limiting, and data masking.
- **Reliability:** Accurate matching of donors and recipients based on established medical compatibility tables.
- **Scalability:** Modular backend structure (Blueprints) to allow for future feature additions like SMS integration or GPS mapping.

---

## 7. Other Requirements
- **Rate Limiting:** The API must restrict users to a maximum number of requests (e.g., 5 per minute) to prevent spam.
- **Data Validation:** All input forms must have regex-based validation for phone numbers (10 digits) and names.
- **Compatibility Logic:** The system must strictly follow the O/A/B/AB +/- compatibility matrix for donor matching.
