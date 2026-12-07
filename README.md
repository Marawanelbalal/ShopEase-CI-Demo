# ShopEase — CSAI 203 Lab 7: MVC in Flask

This project follows the supplied Lab 7 scenario and structure.

- MVC architecture only.
- No database, CSV, or file storage.
- No Design Patterns (Repository, Singleton, Factory, etc.).
- Sample data is hardcoded in the Model classes and held in memory.

## Project structure

```text
ShopEase/
├── app.py
├── controllers/
│   ├── __init__.py
│   ├── user_controller.py
│   └── product_controller.py
├── models/
│   ├── __init__.py
│   ├── user.py
│   └── product.py
├── templates/
│   ├── base.html
│   ├── user/
│   │   ├── list.html
│   │   └── profile.html
│   └── product/
│       └── list.html
├── static/
│   └── style.css
└── requirements.txt
```

## Run on Windows PowerShell

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

If activation is blocked:

```powershell
python -m pip install -r requirements.txt
python app.py
```

## Pages
- http://127.0.0.1:5000/users/
- http://127.0.0.1:5000/users/1
- http://127.0.0.1:5000/products/

## MVC responsibilities
- **Model:** User and Product classes represent data and return the sample in-memory objects.
- **View:** Jinja2 templates display the data.
- **Controller:** Blueprints define routes, call the relevant Model methods, and pass results to templates.

The sample data resets whenever the app restarts. This is expected because no persistent storage is used.
