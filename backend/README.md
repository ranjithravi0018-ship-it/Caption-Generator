# AI Caption Generator - Backend

Django REST Framework backend for the AI Caption Generator application.

## Setup

### 1. Create a virtual environment

```bash
python -m venv venv
source venv/Scripts/activate  # On Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 5. Start the development server

```bash
python manage.py runserver
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Generate Caption
- **POST** `/api/generate/`
- Request body:
  ```json
  {
    "topic": "coffee",
    "style": "funny"
  }
  ```

### Save Caption
- **POST** `/api/save/`
- Request body:
  ```json
  {
    "topic": "coffee",
    "style": "funny",
    "generated_text": "I need coffee to function"
  }
  ```

### Get History
- **GET** `/api/history/`

### Delete Caption
- **DELETE** `/api/delete/<id>/`

### Toggle Favorite
- **PATCH** `/api/favorite/<id>/`

## Caption Styles

- funny
- aesthetic
- attitude
- romantic
- sad
- trending

## Testing with Postman

Import the provided Postman collection to test all endpoints.

## Admin Panel

Access Django admin at `http://localhost:8000/admin/`

## Notes

- CORS is enabled for `localhost:3000` (React frontend)
- SQLite database is used by default
- AI model uses HuggingFace's GPT2
