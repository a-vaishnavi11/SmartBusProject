# VIT Vellore — School of Computer Science and Engineering (SCOPE)
## Course: MDI3004 – Intelligent Database Systems
### Digital Assignment 1: ER & EER Diagram Design

---

## 1. Project Title
**Smart Bus Tracking and Crowd Prediction System**

---

## 2. Real-World System Assumptions & Constraints
To ensure the system represents a complete, real-world database design rather than a basic system, the following business rules and database constraints are established:

1. **User Classification (Generalization)**: All individuals logging into the system are classified under a superclass entity **USER**. A user must be categorized as either a **PASSENGER** (e.g., student/employee) or an **ADMIN** (staff/operator). They cannot be both, and every user must belong to one of these groups (Disjoint, Total Specialization).
2. **Passenger Passes (Weak Entity)**: A **PASSENGER_PASS** cannot exist without a valid **PASSENGER** account. If a passenger account is deleted, their associated pass is automatically cascade-deleted.
3. **Buses and Seats (Weak Entity)**: A **SEAT** is a weak entity uniquely identified by its seat number only within a specific **BUS**. If a bus is decommissioned, its seating configuration is removed.
4. **Maintenance Logs**: A **BUS** can undergo multiple maintenance inspections over time, documented in a **MAINTENANCE_LOG** for cost auditing.
5. **Routes and Stops (M:N Relationship with Attributes)**: A **ROUTE** consists of multiple **BUS_STOPS**. A single **BUS_STOP** can belong to multiple routes (e.g., Majestic Bus Stand). To model the exact order, the relationship contains a **Stop_Sequence_No** attribute (e.g., Stop 1, Stop 2).
6. **Trips (Ternary Association / Aggregation)**: A scheduled **TRIP** connects a **BUS**, a **DRIVER**, and a **ROUTE** at a specific scheduled time.
7. **Feedback**: A **PASSENGER** can submit multiple ratings and comment logs (**FEEDBACK**) about their trip experience to help improve routes.

---

## 3. Entity-Relationship (ER) Diagram

The ER diagram models the structural data and standard tables. It contains **10 core entities** satisfying the assignment requirements.

### A. List of Entities & Attributes
1. **USER** (Superclass)
   * Attributes: `User_ID` (Primary Key), `Username`, `Password_Hash`, `Email`, `Created_At`.
2. **DRIVER**
   * Attributes: `Driver_ID` (Primary Key), `Name`, `License_Number`, `Phone`, `Salary`.
3. **ROUTE**
   * Attributes: `Route_ID` (Primary Key), `Route_Name`, `Start_Point`, `End_Point`, `Distance_KM`.
4. **BUS**
   * Attributes: `Bus_ID` (Primary Key), `Bus_Number`, `Capacity`, `Status`, `Current_Location_Lat`, `Current_Location_Lng`.
5. **BUS_STOP**
   * Attributes: `Stop_ID` (Primary Key), `Stop_Name`, `Latitude`, `Longitude`.
6. **PASSENGER_PASS** (Weak Entity)
   * Attributes: `Pass_Number` (Partial Key / Discriminator), `Valid_From`, `Valid_Until`, `Status`, `QR_Code_Data`.
7. **SEAT** (Weak Entity)
   * Attributes: `Seat_Number` (Partial Key / Discriminator), `Status` (Available / Occupied / Reserved).
8. **TRIP**
   * Attributes: `Trip_ID` (Primary Key), `Scheduled_Time`, `Actual_Time`, `Status`.
9. **MAINTENANCE_LOG**
   * Attributes: `Log_ID` (Primary Key), `Log_Date`, `Description`, `Cost`.
10. **FEEDBACK**
    * Attributes: `Feedback_ID` (Primary Key), `Rating`, `Comments`, `Timestamp`.

---

### B. ER Diagram (Mermaid Representation)
*Copy this code block directly into **Draw.io** (`Arrange -> Insert -> Advanced -> Mermaid...`) to instantly auto-generate your digital diagram.*

```mermaid
erDiagram
    USER {
        int user_id PK
        string username
        string password_hash
        string email
        datetime created_at
    }
    DRIVER {
        int driver_id PK
        string name
        string license_number
        string phone
        decimal salary
    }
    ROUTE {
        int route_id PK
        string route_name
        string start_point
        string end_point
        float distance_km
    }
    BUS {
        int bus_id PK
        string bus_number
        int capacity
        string status
        float current_location_lat
        float current_location_lng
    }
    BUS_STOP {
        int stop_id PK
        string stop_name
        float latitude
        float longitude
    }
    PASSENGER_PASS {
        string pass_number PK "Partial Key"
        date valid_from
        date valid_until
        string status
        string qr_code_data
    }
    SEAT {
        int seat_number PK "Partial Key"
        string status
    }
    MAINTENANCE_LOG {
        int log_id PK
        date log_date
        string description
        decimal cost
    }
    FEEDBACK {
        int feedback_id PK
        int rating
        string comments
        datetime timestamp
    }
    TRIP {
        int trip_id PK
        datetime scheduled_time
        datetime actual_time
        string status
    }

    %% Relationships and Cardinalities
    USER ||--o| PASSENGER_PASS : "possesses (1:1)"
    USER ||--o{ FEEDBACK : "submits (1:N)"
    BUS ||--|{ SEAT : "contains (1:N)"
    BUS ||--o{ MAINTENANCE_LOG : "undergoes (1:N)"
    BUS ||--o{ TRIP : "assigned_to (1:N)"
    DRIVER ||--o{ TRIP : "operates (1:N)"
    ROUTE ||--o{ TRIP : "scheduled_for (1:N)"
    ROUTE }o--o{ BUS_STOP : "has_stop (M:N)"
```

---

## 4. Enhanced Entity-Relationship (EER) Diagram

The EER diagram extends the basic database schema by introducing **Specialization (Inheritance)**, **Weak Entities with Identifying Relationships**, and **Aggregation**.

### Key EER Concepts Implemented:
1. **Generalization/Specialization**:
   * **Superclass**: `USER`
   * **Subclasses**: `PASSENGER` and `ADMIN`
   * **Constraint**: Disjoint (d) & Total Participation (Double Line). Every user must be either a Passenger or an Admin.
   * **Subclass-Specific Attributes**:
     * `PASSENGER` inherits all attributes of `USER` and adds `Favourite_Route`, `Total_Trips`, and `Last_Trip_Date`.
     * `ADMIN` inherits all attributes of `USER` and adds `Access_Level` and `Department`.
2. **Weak Entities & Identifying Relationships**:
   * `PASSENGER_PASS` is a weak entity. It depends on `PASSENGER` via the identifying relationship **ISSUED_FOR** (double diamond).
   * `SEAT` is a weak entity. It depends on `BUS` via the identifying relationship **CONTAINED_IN** (double diamond).
3. **Aggregation**:
   * The relationship between **ROUTE** and **BUS_STOP** (the M:N relationship **ROUTE_HAS_STOP**, containing the attribute `Stop_Sequence_No`) is aggregated as a single higher-level concept. This aggregation is then connected to **TRIP** to schedule arrival updates for each stop along a route.

---

### EER Diagram (Mermaid Representation)
*Copy this code block directly into **Draw.io** (`Arrange -> Insert -> Advanced -> Mermaid...`) to instantly auto-generate your digital EER diagram.*

```mermaid
classDiagram
    %% Generalization/Specialization
    class USER {
        +int user_id (PK)
        +string username
        +string password_hash
        +string email
        +datetime created_at
    }
    class PASSENGER {
        +string favourite_route
        +int total_trips
        +date last_trip_date
    }
    class ADMIN {
        +string access_level
        +string department
    }
    USER <|-- PASSENGER : Inherits / Specializes (Disjoint, Total)
    USER <|-- ADMIN : Inherits / Specializes (Disjoint, Total)

    %% Weak Entities
    class PASSENGER_PASS {
        +string pass_number (Partial Key)
        +date valid_from
        +date valid_until
        +string status
        +string qr_code_data
    }
    PASSENGER "1" -- "0..1" PASSENGER_PASS : Weak Connection (Has Pass)

    class BUS {
        +int bus_id (PK)
        +string bus_number
        +int capacity
        +string status
        +float current_location_lat
        +float current_location_lng
    }
    class SEAT {
        +int seat_number (Partial Key)
        +string status
    }
    BUS "1" -- "many" SEAT : Weak Connection (Contains Seats)

    %% Aggregation & Operational Entities
    class ROUTE {
        +int route_id (PK)
        +string route_name
        +string start_point
        +string end_point
        +float distance_km
    }
    class BUS_STOP {
        +int stop_id (PK)
        +string stop_name
        +float latitude
        +float longitude
    }
    class ROUTE_STOP_AGGREGATION {
        +int route_id (FK)
        +int stop_id (FK)
        +int stop_sequence_no
    }
    ROUTE "1" -- "many" ROUTE_STOP_AGGREGATION : Aggregated
    BUS_STOP "1" -- "many" ROUTE_STOP_AGGREGATION : Aggregated

    class TRIP {
        +int trip_id (PK)
        +datetime scheduled_time
        +datetime actual_time
        +string status
    }
    ROUTE_STOP_AGGREGATION "1" -- "many" TRIP : Scheduled For
    BUS "1" -- "many" TRIP : Runs
    
    class DRIVER {
        +int driver_id (PK)
        +string name
        +string license_number
        +string phone
        +decimal salary
    }
    DRIVER "1" -- "many" TRIP : Operates
```

---

## 5. Participation & Cardinality Constraints Table

| Entity A | Relationship | Entity B | Cardinality | Participation (A) | Participation (B) | Constraint Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **USER** | Possesses | **PASSENGER_PASS** | 1 : 1 | Partial | Total | Not every user has a pass (admins do not), but every pass must link to a valid passenger. |
| **PASSENGER** | Submits | **FEEDBACK** | 1 : N | Partial | Total | A passenger doesn't have to leave reviews, but reviews must be submitted by a passenger. |
| **BUS** | Contains | **SEAT** | 1 : N | Total | Total | A bus must have seats, and seats cannot exist without a bus. |
| **BUS** | Undergoes | **MAINTENANCE_LOG**| 1 : N | Partial | Total | A bus might be brand new and have no logs, but every log must audit a specific bus. |
| **BUS** | Assigned to | **TRIP** | 1 : N | Partial | Total | A bus can be parked/inactive, but a trip cannot run without an assigned bus. |
| **DRIVER** | Operates | **TRIP** | 1 : N | Partial | Total | A driver can be on leave, but a trip must have an operator driving it. |
| **ROUTE** | Scheduled for| **TRIP** | 1 : N | Total | Total | Every route must have scheduled trips, and a trip must run on a valid route. |
| **ROUTE** | Has Stop | **BUS_STOP** | M : N | Total | Total | A route must have at least 2 stops, and a bus stop must belong to at least 1 route. |

---

## 6. How to Generate the Visual PDF Document
To export this assignment as a professional, digital PDF:

1. **Draw.io Import**:
   * Open [Draw.io](https://app.diagrams.net/).
   * Click **Arrange** (in the top menu) ➔ **Insert** ➔ **Advanced** ➔ **Mermaid**.
   * Paste the Mermaid code for the **ER Diagram** from Section 3B. Click **Insert**. The diagram is generated automatically.
   * Repeat the step in a new tab for the **EER Diagram** using the code from Section 4.
2. **Export to PDF**:
   * Adjust the colors, styles, or labels as desired.
   * Click **File** ➔ **Export As** ➔ **PDF**.
   * Save the file as `MDI3004_DA1_ER_EER.pdf`.
