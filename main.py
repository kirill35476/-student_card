from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import Optional
import jinja2

app = FastAPI()

# Подключаем статические файлы (CSS)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Создаем окружение Jinja2 вручную (обходим баг)
env = jinja2.Environment(
    loader=jinja2.FileSystemLoader("templates"),
    autoescape=True
)

# Данные
students = [
    {"name": "Маша", "grade": 7, "hobby": "рисование"},
    {"name": "Петя", "grade": 8, "hobby": "футбол"},
    {"name": "Аня", "grade": 7, "hobby": "музыка"},
]

books = [
    {"id": 1, "title": "Мастер и Маргарита", "author": "Булгаков", "year": 1967},
    {"id": 2, "title": "Преступление и наказание", "author": "Достоевский", "year": 1866},
    {"id": 3, "title": "Война и мир", "author": "Толстой", "year": 1869},
]

guest_messages = [
    {"author": "Маша", "message": "Отличный сайт!", "date": "2024-01-15"},
    {"author": "Петя", "message": "Всё работает!", "date": "2024-01-16"},
    {"author": "Аня", "message": "Очень полезно!", "date": "2024-01-17"},
]


# Функция для рендеринга шаблонов
def render(template_name: str, **kwargs):
    template = env.get_template(template_name)
    return HTMLResponse(content=template.render(**kwargs))


# Главная страница
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return render("index.html", request=request)


# Ученики с фильтрацией
@app.get("/students", response_class=HTMLResponse)
async def students_list(request: Request, grade: Optional[int] = None):
    if grade:
        filtered = [s for s in students if s["grade"] == grade]
        title = f"{grade} класс"
    else:
        filtered = students
        title = "Все ученики"

    return render("students.html",
                  request=request,
                  students=filtered,
                  title=title,
                  current_grade=grade)


# Профиль ученика
@app.get("/student/{name}", response_class=HTMLResponse)
async def student_profile(request: Request, name: str):
    student = None
    for s in students:
        if s["name"].lower() == name.lower():
            student = s
            break

    if not student:
        return render("404.html", request=request, name=name)

    return render("profile.html", request=request, student=student)


# Список книг
@app.get("/books", response_class=HTMLResponse)
async def books_list(request: Request):
    return render("books.html", request=request, books=books)


# Детали книги
@app.get("/book/{book_id}", response_class=HTMLResponse)
async def book_detail(request: Request, book_id: int):
    book = None
    for b in books:
        if b["id"] == book_id:
            book = b
            break

    if not book:
        return render("404.html", request=request, name="Книга")

    return render("book_detail.html", request=request, book=book)


# Гостевая книга
@app.get("/guestbook", response_class=HTMLResponse)
async def guestbook(request: Request):
    return render("guestbook.html", request=request, messages=guest_messages)