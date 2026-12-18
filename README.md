# AdaptiveEdu ML

A Django-based personalized educational learning platform.

## Features
- Learner, Teacher, and Administrator dashboards
- Bayesian Knowledge Tracing
- Adaptive assessments
- Machine learning with scikit-learn
- NLP misconception analysis
- Personalized content generation
- Teacher content review
- Knowledge gap analytics

## Technology Stack
- Python 3.11+
- Django 5
- Django REST Framework
- SQLite and PostgreSQL
- scikit-learn and NLTK
- Bootstrap 5
- Gunicorn and WhiteNoise

## Local Setup
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd personalized-learning-ml
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Run Tests
```bash
python manage.py test
```

## Production Deployment
Configure DJANGO_SECRET_KEY, DJANGO_DEBUG=False, DJANGO_ALLOWED_HOSTS, CSRF_TRUSTED_ORIGINS, and PostgreSQL settings.

```bash
python manage.py collectstatic --noinput
python manage.py migrate
gunicorn iml_system.wsgi:application
```

## License
For educational and learning purposes.
