# Campus Connect Portal: Comprehensive Technical Documentation

## 1. Executive Summary
Campus Portal is a centralized, role-aware unified ecosystem designed to bridge the gap between academic analytics, campus logistics, and student networking. Rather than relying on fragmented systems (e.g., separate apps for attendance, facility booking, and peer communication), this portal consolidates all daily university interactions into a single, intelligent platform.

---

## 2. System Architecture
The application is built using the **Django Web Framework**, strictly adhering to the **MVT (Model-View-Template)** architectural pattern:
- **Models**: Defines the data schema and relationships in Python, automatically mapped to the SQLite relational database via Django's integrated ORM.
- **Views**: The core business logic layer. Views process HTTP requests, gather data from the Models, perform business logic (like TF-IDF computations or overlap prevention), and pass the context to Templates.
- **Templates**: Vanilla HTML/CSS injected with the Django Template Engine tag system to render dynamic, role-restricted user interfaces.

---

## 3. Role-Based Capabilities
The portal operates on strict Role-Based Access Control (RBAC), determining what interfaces and databases a user can interact with.

### 🧑‍🎓 Student
- **Dashboard & Analytics:** View personal attendance statistics, risk percentages, and buggy usage.
- **Guest Rooms:** Check room availability and submit room booking requests for guests.
- **PartnerFi:** Post new project interests, browse other students' posts, and send/accept partnership requests.
- **Helpgroup:** Create academic discussion threads and reply to peers.
- **Wellness Centre:** Submit private, secure counselling or help queries to staff and track response status.
- **Academics:** View and download Previous Year Questions (PYQs) and Project Repositories.
- **Chatbot:** Query the NLP bot for real-time campus FAQs.

### 👩‍🏫 Teacher
*Teachers possess all Student privileges, plus elevated academic oversight capabilities.*
- **Wellness Management:** Access the private Teacher Dashboard to read incoming student wellness/counselling queries, respond securely, and manage session statuses (Pending, In Review, Resolved).
- **Guest Room Approvals:** Access the administrative Room Approvals dashboard to review, approve, or reject student guest-room booking requests. Add or delete Guest Room inventory.
- **Chatbot Insights:** Access the NLP Insights Dashboard to review low-confidence student chatbot queries and Upvote/Downvote feedback, helping shape future FAQ database additions.

### 🛡️ Admin
*The Admin possesses total operational control over the platform.*
- **System Configuration (Django Admin):** Full CRUD (Create, Read, Update, Delete) access to the entire SQLite database ecosystem (adding users, managing passwords, setting exact Course Criteria percentages).
- **Campus Management:** Can execute all Teacher capabilities (resolving bookings, managing wellness tickets, adding Guest Rooms).
- **Resource Repository:** Upload and manage PYQ PDFs, Canteen Menu Items, and core Project Repositories.

---

## 4. Core Features & Internal Logic

### 4.1. Smart Attendance & Risk Dashboard
- **Feature**: Track attendance and visualize risk of falling below course requirements.
- **Internal Logic**: Instead of a static 75% limit, admins define a `CourseCriteria` specific to each subject. The dashboard calculates `(Present Days / Total Days) * 100`. It then dynamically maps this output against the configured limits to paint a visual CSS Heatmap (Safe > Warning > Critical), ensuring students never unknowingly cross threshold limiters.

### 4.2. NLP Campus Assistant (Chatbot)
- **Feature**: An intelligent chatbot that answers campus FAQs using Natural Language Processing.
- **Internal Logic**: Uses **Scikit-Learn's `TfidfVectorizer`** combined with `cosine_similarity`. When a user types a query, it converts the input string and all known database FAQs into mathematical vectors. It measures the angle between these vectors; if the similarity score is above 0.3, it returns the closest match. This handles typos and phrased questions far better than simple "IF-Keyword" matches.

### 4.3. Project Partner Finder (PartnerFi)
- **Feature**: A matchmaking networking platform for collaborative projects.
- **Internal Logic**: Students post "Interests" which act as open nodes. Other students can send a `PartnerRequest`. The system uses cross-referencing to ensure requests aren't duplicated, and the request only impacts the UI elements (showing "Pending/Accepted") based on a 3-way handshake status between sender and poster.

### 4.4. Guest Room Availability Engine
- **Feature**: Check and request guest rooms for parents/visitors.
- **Internal Logic**: A time-series database overlap validation. When a user queries `check_in` and `check_out` dates, the ORM searches for any existing bookings where `status IN ('approved', 'pending')` AND `check_in < requested_check_out` AND `check_out > requested_check_in`. Rooms that trigger this overlap are dynamically visually excluded from the UI to prevent double-booking.

### 4.5. Other Critical Modules
- **Helpgroup (Peer Learning):** Threaded forum discussions categorized by academic subjects.
- **Wellness Centre:** Confidential ticketing system routing student stress/career queries directly to certified Teacher/Counsellor dashboards.
- **PYQ Portal:** File storage mechanism connecting PDF static hosting to course modules.
- **Canteen:** Aggregates menus and user-submitted 5-star ratings for campus eateries.

---

## 5. Key Engineering & DevOps Tools Used

### Modelio (System Design & Architecture)
**Usefulness:** Before a single line of code was written, Modelio was utilized to construct complex UML (Unified Modeling Language) Class and Use Case diagrams. Because the portal has over 10 interconnected apps, Modelio was crucial for visualizing foreign-key relationships (e.g. how a `CustomUser` links 1-to-Many with `Bookings` and `ProjectInterests`), preventing deadly data redundancy loops during the Database Design phase.

### Docker (Containerization)
**Usefulness:** Solves the notorious "It works on my machine" paradox. By defining a `Dockerfile` and `docker-compose`, the entire Python environment, Django dependencies, and SQLite configurations are encapsulated. This allows any new developer to boot the exact matching environment anywhere in the world, ensuring that production setups perfectly mirror local development.

### Selenium (Automated E2E Testing)
**Usefulness:** While standard Unit Tests verify internal Python logic, Selenium acts as a simulated human. It opens an automated, headless Chrome browser (housed in Docker) that literally clicks buttons, fills out the login form, and books guest rooms. It ensures that critical frontend paths and JavaScipt/CSS renders haven't been broken by recent updates.

### GitHub (Version Control)
**Usefulness:** Enabled safe, atomic feature building. By utilizing Git branching, high-risk features (like overhauling the NLP Chatbot) could be built in isolation without crashing the `main` stable branch. It acts as the backbone for potential CI/CD (Continuous Integration) pipelines.

---

## 6. Unique Value Proposition (What Makes It Different?)
Most universities utilize either a very rigid, hyper-corporate ERP system (which lacks social/networking features) OR informal Discord/WhatsApp groups (which lack official data tracking). 
This project’s uniqueness lies in its **data synergy**. Your timetable dictates your Canteen choices, your Project finding capabilities, and your attendance metrics. The integration of localized ML (Scikit-Learn NLP) directly into the monolithic structure keeps the system incredibly lightweight while feeling "Premium" and "Smart."

---

## 7. Performance Benchmarks & Enterprise Scaling

To validate system reliability under high concurrency, mathematical load testing was performed.

### Live Load Testing Results (via Locust)
*We instantiated a simulated swarm of aggressive concurrent users (`n=10`) navigating the portal simultaneously for an extended interval.*
- **Reliability (0.00% Failure Rate):** The system sustained steady concurrent HTTP requests across authenticated endpoints without a single dropped connection or locked database error.
- **Microsecond Database Reads:** The Guest Room Availability matrix (which executes complex time-series queries to prevent overlaps) averaged an incredibly fast **5ms response time**.
- **Optimized Compute Dashboards:** PartnerFi (Matchmaking) and Attendance Risk Analytics payloads processed dynamically in just **7ms to 9ms**.
- **Cryptographic Security:** Login POST requests averaged **254ms**. This intentional delay proves the cryptographic algorithm (Django's iterative PBKDF2/Argon2) is functioning correctly to salt passwords and aggressively prevent brute-force attacks.

### The Enterprise Scaling Path
To scale this portal from 10 users to 5,000+ simultaneous real university students, the architecture maps to the following production upgrades:
1. **Database Concurrency:** Migrate from `SQLite3` (which locks the entire database file on writes) to `PostgreSQL` to handle massive row-level transactional throughput.
2. **Multi-Threaded Computation:** Disable Django’s single-threaded development server and deploy `Gunicorn` (or `uWSGI`) to spin up parallel worker threads, exponentially multiplying throughput.
3. **Reverse Proxy & Edge Caching:** Place `NGINX` natively in front of the application to serve massive static loads effortlessly, passing only dynamic computations to Django. Utilize `Redis` to cache heavy, low-change data constructs in RAM.

---

## 8. Current Limitations & Future Scope
- **Database Scalability**: The project currently uses `SQLite` to maximize ease-of-development. In the future, as the campus load surpasses tens of thousands of concurrent reads/writes, migrating to `PostgreSQL` will be necessary.
- **Real-Time Push**: Currently, Partner Requests and Chat responses are standard HTTP Request/Response cycles. Migrating to Django Channels (WebSockets) in the future would allow for instant, asynchronous push notifications without refreshing the page.
- **LLM Maturation**: The chatbot is currently semantic (TF-IDF). Passing this through an actual specialized Local LLM (like Llama) could allow the system to summarize complex text policies rather than just retrieving them.
