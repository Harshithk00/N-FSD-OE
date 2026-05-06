# Notes Hub: Online Notes Sharing Platform

Welcome to **Notes Hub**, a centralized platform designed to simplify the sharing and organization of academic study materials. 

This document is divided into two sections: a **Non-Technical Overview** designed for general users and stakeholders, and a **Technical Documentation** section designed for developers and evaluators.

---

## 1. Non-Technical Overview (For General Users)

### What is Notes Hub?
Notes Hub is an intuitive web application that allows students and educators to seamlessly upload, categorize, and download study materials (such as PDFs). Instead of scrambling through endless group chats or emails to find notes before an exam, users can visit Notes Hub to find everything neatly organized by subject.

### Key Features
*   **Organized Subjects:** Study materials are sorted into clear categories (e.g., *Computer Networks*, *Full Stack Development*, *IOT*).
*   **Simple Uploads:** Anyone can easily share their knowledge by uploading a PDF document and adding a brief description.
*   **Instant Access:** Notes are available for download 24/7 with a single click.
*   **Clean Design:** The interface is designed to be visually appealing, distraction-free, and easy to navigate on both desktop and mobile devices.

### How to Use the Platform
1.  **Finding Notes:** Go to the home page, select your desired subject, and browse the available notes. Click "Download PDF" to save it to your device.
2.  **Uploading Notes:** Click the "Upload Note" button at the top of the screen. Select the subject category, choose your PDF file, enter a title, and click upload. Your note will immediately become available to everyone.

---

## 2. Technical Documentation (For Developers & Evaluators)

### Architecture & Tech Stack
The application is built using a lightweight, efficient, and robust technology stack:
*   **Backend Framework:** Python with Django (MVT - Model View Template architecture)
*   **Database:** SQLite (Lightweight relational database ideal for simple to medium-scale data storage)
*   **Frontend Interface:** HTML5, Django Templates, and Vanilla CSS. The design relies on modern CSS features (Grid/Flexbox, custom properties) rather than heavy frontend frameworks like React or Bootstrap, ensuring lightning-fast load times.

### Database Models
The application relies on two primary data models with a one-to-many relationship:
1.  **Subject Model:** Represents a course or category (e.g., "Full Stack Development"). 
    *   Fields: `name` (String, Unique), `description` (Text).
2.  **Note Model:** Represents the uploaded file.
    *   Fields: `title` (String), `subject` (Foreign Key -> Subject), `file` (FileField), `description` (Text), `uploaded_at` (DateTime).

### Storage Mechanism
*   **Database:** Metadata (titles, timestamps, relationships) is stored within the `db.sqlite3` file.
*   **Media Files:** The actual uploaded PDF documents are stored locally on the server's filesystem in the `/media/notes/` directory, rather than bloating the database. Django serves these files directly via the configured `MEDIA_URL`.

### Local Setup & Installation Guide

#### Prerequisites
*   Python 3.8+ installed on your system.

#### Installation Steps
1.  **Navigate to the project directory:**
    ```bash
    cd "FSD project"
    ```
2.  **Activate the Virtual Environment:**
    ```bash
    source venv/bin/activate
    ```
3.  **Install Dependencies:**
    *(If running on a new machine, ensure Django is installed)*
    ```bash
    pip install django
    ```
4.  **Run Database Migrations:**
    ```bash
    python manage.py makemigrations
    python manage.py migrate
    ```
5.  **Start the Development Server:**
    ```bash
    python manage.py runserver
    ```
6.  **Access the Application:**
    Open a web browser and navigate to `http://127.0.0.1:8000/`.

#### Administrative Access
To manage the backend data (add/remove subjects, moderate notes):
*   Navigate to `http://127.0.0.1:8000/admin`
*   Use the superuser credentials created during setup.

---
*Developed as part of the FSD Project.*
