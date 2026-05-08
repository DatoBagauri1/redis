# Django + Celery + Railway Redis

ეს პროექტი არის სასწავლო მაგალითი Django REST Framework-ისა და Celery-ის გამოყენებისთვის. პროექტი იყენებს ონლაინ Redis-ს Railway-დან და არ იყენებს არც Docker-ს და არც ლოკალურ Redis-ს.

## რა არის Celery

Celery არის Python-ის ბიბლიოთეკა, რომელიც საშუალებას გვაძლევს მძიმე ან დროიანი სამუშაოები გავუშვათ ფონურ პროცესში. მაგალითად, თუ მოთხოვნის დროს საჭიროა 10 წამით ლოდინი ან იმეილის გაგზავნა, ეს სამუშაო შეიძლება გადავცეთ Celery worker-ს და Django-მ მომხმარებელს პასუხი მაშინვე დაუბრუნოს.

## რა არის ასინქრონული task

ასინქრონული task არის სამუშაო, რომელიც მთავარ Django request-response პროცესს არ აჩერებს. მომხმარებელი აგზავნის POST request-ს, Django ამატებს task-ს Redis queue-ში, პასუხს აბრუნებს მაშინვე, ხოლო Celery worker task-ს ფონურად ასრულებს.

## რატომ ვიყენებთ Redis-ს

Redis ამ პროექტში გამოიყენება როგორც Celery broker და result backend. Broker იღებს task-ს Django-დან და გადასცემს Celery worker-ს. Result backend ინახავს task-ის შედეგს, თუ მოგვიანებით მისი ნახვა დაგვჭირდება.

## როგორ გამოიყენება Railway Redis URL

Railway Redis URL ინახება `.env` ფაილში:

```env
REDIS_URL=redis://default:password@host:port
```

`celery_project/settings.py` კითხულობს `.env` ფაილს `python-dotenv`-ით და აყენებს:

```python
CELERY_BROKER_URL = os.getenv("REDIS_URL")
CELERY_RESULT_BACKEND = os.getenv("REDIS_URL")
```

მნიშვნელოვანია: რეალური Redis URL არ უნდა აიტვირთოს GitHub-ზე. ამიტომ `.env` დამატებულია `.gitignore`-ში, ხოლო მაგალითისთვის არსებობს `.env.example`.

## ინსტალაცია

```powershell
python -m venv env
```

Windows PowerShell:

```powershell
env\Scripts\Activate
```

```powershell
pip install -r requirements.txt
```

```powershell
python manage.py migrate
```

## Django სერვერის გაშვება

Terminal 1:

```powershell
python manage.py runserver
```

## Celery worker-ის გაშვება

Terminal 2:

```powershell
celery -A celery_project worker --loglevel=info --pool=solo
```

`--pool=solo` საჭიროა Windows PowerShell-ზე, რომ Celery worker-მა სწორად იმუშაოს Windows გარემოში.

## API endpoint-ების ტესტირება

POST `http://127.0.0.1:8000/api/delay-task/`

JSON:

```json
{
  "text": "Hello background task"
}
```

POST `http://127.0.0.1:8000/api/email-task/`

JSON:

```json
{
  "email": "test@example.com"
}
```

POST `http://127.0.0.1:8000/api/login-demo/`

JSON:

```json
{
  "username": "dato",
  "email": "test@example.com"
}
```

## მოსალოდნელი შედეგი

Django პასუხს აბრუნებს მაშინვე. Celery worker-ის terminal-ში გამოჩნდება task-ების log-ები. `delay_print_task` 10 წამს იცდის და შემდეგ ბეჭდავს ტექსტს. `email_simulation_task` ბეჭდავს:

```text
Email successfully sent to test@example.com
```

## შემოწმება

პროექტის შესამოწმებლად გაუშვი:

```powershell
python manage.py check
```

თუ ყველაფერი სწორად არის დაყენებული, მიიღებ შეტყობინებას:

```text
System check identified no issues
```
