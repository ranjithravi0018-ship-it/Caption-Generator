# AI Caption Generator - Full Stack Project

A complete full-stack web application for generating AI-powered captions using React, Django REST Framework, and HuggingFace transformers.

## Project Structure

```
AI Caption Generator/
├── backend/
│   ├── backend/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   ├── asgi.py
│   │   └── __init__.py
│   ├── captions/
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── apps.py
│   ├── manage.py
│   ├── requirements.txt
│   └── README.md
│
└── frontend/
    ├── public/
    │   └── index.html
    ├── src/
    │   ├── components/
    │   │   ├── Navbar.jsx
    │   │   ├── Navbar.css
    │   │   ├── CaptionForm.jsx
    │   │   ├── CaptionForm.css
    │   │   ├── CaptionResult.jsx
    │   │   ├── CaptionResult.css
    │   │   ├── History.jsx
    │   │   └── History.css
    │   ├── utils/
    │   │   └── api.js
    │   ├── App.js
    │   ├── App.css
    │   ├── index.js
    │   └── index.css
    ├── package.json
    ├── .env
    └── README.md
```

## Quick Start

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/Scripts/activate  # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Start the server:
   ```bash
   python manage.py runserver
   ```

Backend will run on: `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

Frontend will open at: `http://localhost:3000`

## Features

### 🎯 Caption Generation
- Generate AI captions using HuggingFace transformers (GPT2)
- Multiple caption styles: funny, aesthetic, attitude, romantic, sad, trending
- Real-time caption preview

### 💾 Caption Management
- Save generated captions to database
- View complete caption history
- Delete unwanted captions
- Mark captions as favorites

### 🎨 User Interface
- Clean, modern Bootstrap 5 design
- Responsive layout (mobile-friendly)
- Smooth animations and transitions
- Loading states and error handling
- Toast notifications

### 🔧 Backend Features
- RESTful API with Django REST Framework
- SQLite database for persistence
- CORS enabled for frontend communication
- Comprehensive error handling
- Admin panel for caption management

## API Documentation

### Endpoints

#### POST `/api/generate/`
Generate a new caption
```json
{
  "topic": "coffee",
  "style": "funny"
}
```

#### POST `/api/save/`
Save a caption to database
```json
{
  "topic": "coffee",
  "style": "funny",
  "generated_text": "I need coffee..."
}
```

#### GET `/api/history/`
Get all saved captions

#### DELETE `/api/delete/<id>/`
Delete a caption by ID

#### PATCH `/api/favorite/<id>/`
Toggle favorite status of a caption

## Available Caption Styles

- **funny** 😂 - Humorous captions
- **aesthetic** 🎨 - Beautiful, artistic captions
- **attitude** 💪 - Bold, confident captions
- **romantic** 💕 - Romantic captions
- **sad** 💔 - Emotional captions
- **trending** 🔥 - Trendy, popular captions

## Technologies Used

### Backend
- Django 4.2
- Django REST Framework 3.14
- HuggingFace Transformers
- SQLite3
- Python 3.8+

### Frontend
- React 18.2
- React Router 6.11
- Bootstrap 5.2
- CSS3
- Fetch API

## Development

### Running Tests

Backend:
```bash
cd backend
python manage.py test
```

### Building for Production

Frontend:
```bash
cd frontend
npm run build
```

Backend:
```bash
cd backend
python manage.py collectstatic
```

## Environment Variables

### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:8000/api
```

### Backend (backend/settings.py)
- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode (set to False in production)
- `ALLOWED_HOSTS` - Allowed host domains

## CORS Configuration

CORS is pre-configured to accept requests from:
- `http://localhost:3000`
- `http://127.0.0.1:3000`

To add more origins, edit `backend/settings.py` `CORS_ALLOWED_ORIGINS` list.

## Common Issues

### CORS Errors
- Ensure frontend is running on `localhost:3000`
- Ensure backend is running on `localhost:8000`
- Check CORS_ALLOWED_ORIGINS in backend settings

### API Endpoint Not Found
- Ensure backend migrations are run
- Verify backend is running on correct port

### Model Not Loading
- The app includes a fallback if transformers model doesn't load
- First time loading may take time to download the model

## Contributing

Feel free to fork, modify, and improve the project!

## License

This project is open source and available for personal and commercial use.

## Support

For issues or questions, please check the individual README files in:
- `backend/README.md` - Backend documentation
- `frontend/README.md` - Frontend documentation
