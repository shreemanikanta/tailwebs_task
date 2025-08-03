# Teacher Portal 
A secure Django-based backend application that allows teachers to log in, manage student marks, and maintain an audit trail for mark updates. Built with custom authentication, secure session handling, and inline editing for seamless user experience.


## Setup Instructions
1. **Clone the repo**  
```bash
git clone https://github.com/your-username/teacher-portal.git
cd teacher-portal
```

2. **Create a virtual environment and activate it**  
```bash
python -m venv env
source env/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run migrations**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Run the server**
```bash
python manage.py runserver
```


## Features
  - **Custom Authentication**  
  - Manual login system without Django’s default auth.
  - Passwords are salted and hashed using HMAC for enhanced security.

  - **Session Management with Token**  
  - Secure session tokens generated and verified using HMAC with a secret key.
  - Stored in `HttpOnly` cookies for protection against XSS.

  - **Student Record Management**
  - Add new records for a student & subject.
  - Inline edit of marks directly in the record list.
  - Record deletion with confirmation.
  - Validation ensures marks are always between 0 and 100.

  - **Audit Logging**
  - Every update to a student's marks logs the old and new value.
  - Logged by teacher, subject, and student.

  - **User Interface (HTML + Bootstrap)**
  - Modal form for adding new records.
  - Visual success and error messages.


## Security Considerations

- **No use of Django's built-in auth.** All authentication and session logic is custom-built.
- **HMAC with salt** used for secure password storage.
- **Manual session token** signed using `SECRET_KEY` to prevent tampering.
- **Token stored in `HttpOnly` cookies** — inaccessible to JavaScript.
- **CSRF tokens** included on all forms.
- **XSS and SQL injection protection** by sanitizing inputs and using Django ORM.


## Challenges Faced
**Custom Authentication**  
Implementing secure token generation, storage in cookies, and verification without Django sessions required careful design and HMAC signing.

**Handling inline editing UX**
Updating marks directly in the UI while syncing with the backend and triggering audit logs without page reloads took extra effort.


## Time Taken
Total Duration: Approx 15 hours