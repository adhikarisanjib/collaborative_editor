# Collaborative Editor

This is a collaborative editor that allows multiple users to edit a document at the same time. It is built using Django Channels and Websockets.


## Installation

Clone the repository and navigate to the project directory
```bash
git clone https://github.com/adhikarisanjib/collaborative_editor_test.git
```

Change to the project directory
```bash
cd collaborative_editor_test
```

Create a virtual environment
```bash
python3 -m venv venv
```

Activate the virtual environment
```bash
source venv/bin/activate
```

Install the requirements
```bash
pip install -r requirements.txt
```

Run the migrations
```bash
python manage.py migrate
```

Start the server
```bash
python manage.py runserver
```

Start Celery Worker
```bash
celery -A project.celery worker -l info
```

Start Celery Beat
```bash
celery -A project.celery beat -l info 
```
