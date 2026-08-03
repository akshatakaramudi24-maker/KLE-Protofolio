# Professional Portfolio Web Application

A premium, highly aesthetic portfolio web application built with **Python (Flask)** and **SQLite** on the backend following the Model-View-Controller (MVC) architectural pattern, and **HTML5, CSS3, and JavaScript (ES6)** on the frontend. The project dependencies are managed using `uv`.

## Features
- **MVC Architecture**: Code is split clean and modularly:
  - **Models**: Defines database connections and queries (`models/contact.py`).
  - **Views**: UI components constructed using Jinja2 Templates (`templates/`) and served using custom assets (`frontend/`).
  - **Controllers**: Separates rendering logic (`controllers/main_controller.py`) from REST APIs (`controllers/api_controller.py`).
- **SQLite Database**: Self-contained SQLite database stored in `database/database.db` created dynamically at runtime.
- **REST API Form Integration**: Submit contact inquiries asynchronously with immediate UI toast feedbacks and native loading spinners without reloading.
- **Refined Aesthetics**: Cream and beige theme with elegant typography, slide-in transitions, animated progress indicators, and complete mobile responsiveness.

---

## Project Structure
```
portfolio/
├── app.py                  # Main entry point & app initializer
├── config.py               # Settings and configuration
├── requirements.txt        # Python dependency manifest
├── .gitignore              # Files excluded from git
├── README.md               # Documentation
├── database/
│   ├── connection.py       # DB connection helpers
│   └── database.db         # Auto-generated SQLite Database file
├── models/                 # MVC: Model Layer
│   └── contact.py          # Database queries/inserts for Contacts
├── controllers/            # MVC: Controller Layer
│   ├── main_controller.py  # Route handler for HTML pages
│   └── api_controller.py   # Route handler for JSON REST API
├── templates/              # MVC: View Layer (Jinja2 Layouts)
│   ├── base.html           # Shared outer scaffolding
│   ├── home.html           # Home page layout (replicates reference design)
│   ├── about.html          # About page
│   ├── projects.html       # Projects showcase
│   ├── certifications.html # Professional certifications list
│   ├── skills.html         # Skills progression indicators
│   ├── achievements.html   # Vertical timeline milestones
│   └── contact.html        # Floating labels contact form
└── frontend/               # Static Assets (Flask static_folder)
    ├── css/
    │   └── style.css       # Unified responsive design styles
    ├── js/
    │   └── main.js         # Navigation controls & AJAX fetches
    └── images/
        └── profile.jpg     # Akshata's headshot (Generated)
```

---

## Prerequisites
- **Python 3.8+**
- **uv** (high-speed python package installer, installed on system)

---

## Setup & Running Guide

### 1. Initialize Virtual Environment and Install Dependencies
Open your command prompt or terminal in the project root directory and run:
```bash
# Create the virtual environment using uv
uv venv

# Install package requirements from requirements.txt
uv pip install -r requirements.txt
```

### 2. Activate the Environment (Optional but recommended)
- **Windows PowerShell**:
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **Windows Command Prompt (cmd)**:
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **macOS / Linux**:
  ```bash
  source .venv/bin/activate
  ```

### 3. Run the Development Server
Execute the application entry script:
```bash
python app.py
```
Or use the active virtual environment explicitly:
```bash
.venv\Scripts\python.exe app.py
```

The application will start, initialize the SQLite database table structure automatically, and will be running locally at:
**[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

---

## Hosting on Render

This project includes a [render.yaml](file:///c:/Users/JT%20BCA/Desktop/portfolio/render.yaml) file, allowing you to deploy the application easily onto [Render](https://render.com/).

### Deployment Steps:
1. **Push your code to GitHub**:
   Create a new GitHub repository and push your project directory to it:
   ```bash
   git init
   git add .
   git commit -m "Initial commit of Flask portfolio"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```
2. **Deploy on Render**:
   - Go to [Render Dashboard](https://dashboard.render.com/) and sign in.
   - Click **New +** and select **Blueprint**.
   - Connect your GitHub account and select your portfolio repository.
   - Render will read the `render.yaml` file automatically and configure the Web Service.
   - Click **Approve** to deploy your site.

> [!NOTE]
> By default, the application runs on Render's **Free Instance Tier**, which uses an ephemeral filesystem. This means SQLite data resets when the server sleeps or when you deploy updates.
>
> To persist database records, you can:
> 1. **Upgrade the instance plan** in Render to *Starter* or higher, and uncomment the `disk:` configuration in `render.yaml` to mount a 1GB Persistent Disk.
> 2. **Integrate a managed database** like ElephantSQL, Supabase, or Neon PostgreSQL by adapting the database layer in `database/connection.py`.

