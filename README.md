# CalorieTracker App

A simple and elegant calorie tracking web application built with **Django**, allowing users to monitor their daily food 
intake, track macronutrients (carbs, protein, fats), and visualize progress toward a daily calorie goal.

### Main Page
![Main](screenshots/main_page.png)

---

## Features

- **User Authentication**: Secure login and registration (via Django's built-in auth system).
- **Add & Remove Foods**: Easily add consumed foods from a predefined list and remove them if needed.
- **Daily Calorie Tracking**: Automatically calculates total calories consumed.
- **Progress Bar**: Visual indication of progress toward a daily 2000 kcal goal.
- **Macro Nutrient Breakdown**: Displays carbs, protein, and fats in a clean table.
- **Interactive Pie Chart**: Visualizes macronutrient distribution using **Chart.js**.
- **Responsive Design**: Works smoothly on desktop and mobile devices.
- **Clean UI**: Dark theme with modern styling using pure CSS.

---

## Technologies Used

- **Backend**: Python, Django
- **Frontend**: HTML, CSS, JavaScript (ES6)
- **Visualization**: Chart.js
- **Database**: SQLite (default Django DB)
- **Authentication**: Django Auth System
- **Styling**: Custom CSS (no frameworks)

---

## Project Structure

```
calorietrackerapp/
    ├───calorietrackerapp/    # Project settings
    │   ├───__init__.py
    │   ├───asgi.py
    │   ├───settings.py
    │   ├───urls.py
    │   └───wsgi.py
    ├───tracker/              # Main app
    │   ├───migrations/
    │   │   └───__init__.py
    │   ├───__init__.py
    │   ├───admin.py
    │   ├───apps.py
    │   ├───forms.py
    │   ├───models.py
    │   ├───tests.py
    │   ├───urls.py
    │   └───views.py
    ├───templates/            # Main template
    │   └───index.html
    ├───static/               # Static files
    │   └───styles/
    │       └───main.css
    ├───db.sqlite3            # SQLite database
    └───manage.py             # Django management script
```

---

## How to Run Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/your-username/your-repo-name.git 
   cd your-repo-name
   
2. Create and activate a virtual environment:

    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   
3. Install dependencies:

    ```bash
    pip install -r requirements.txt
   
4. Apply migrations:

    ```bash
    python manage.py makemigrations
    python manage.py migrate
   
5. Run the development server:

    ```bash
    python manage.py runserver
   
6. Open your browser and go to: http://127.0.0.1:8000/

---

## Admin Panel

To access the admin panel:

1. Create a superuser:

    ```bash
    python manage.py createsuperuser
   
2. Go to: http://127.0.0.1:8000/admin
3. Add or manage foods (`Food` model) and user consumption records (`Consume` model).

---

## How to Use

1. Log in or register.
2. Select a food from the dropdown and click "Add".
3. View your daily intake, calories, and macronutrient pie chart.
4. Delete any entry with the "X" button.

The daily calorie goal is set to **2000 kcal** (can be modified in `views.py`). 
