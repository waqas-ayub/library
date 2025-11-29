from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')

from django.shortcuts import render, redirect, get_object_or_404
from .models import Book, Category
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponse

def home(request):
    # simple landing - redirect based on login
    if request.user.is_authenticated:
        # if librarian, go to librarian dashboard
        if request.user.groups.filter(name="Librarian").exists():
            return redirect('librarian-dashboard')
        else:
            return redirect('user-dashboard')
    # not logged in: show login link
    return render(request, 'library/home.html')

def is_librarian(user):
    return user.groups.filter(name="Librarian").exists()

@login_required
def librarian_dashboard(request):
    if not is_librarian(request.user):
        return HttpResponse("Not allowed", status=403)
    books = Book.objects.all()
    return render(request, 'library/librarian_dashboard.html', {'books': books})

@login_required
def add_book(request):
    if not is_librarian(request.user):
        return HttpResponse("Not allowed", status=403)
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        cat_id = request.POST.get('category')
        category = Category.objects.get(id=cat_id)
        Book.objects.create(title=title, author=author, category=category)
        return redirect('librarian-dashboard')
    categories = Category.objects.all()
    return render(request, 'library/add_book.html', {'categories': categories})

@login_required
def update_book(request, book_id):
    if not is_librarian(request.user):
        return HttpResponse("Not allowed", status=403)
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.category_id = request.POST.get('category')
        book.save()
        return redirect('librarian-dashboard')
    categories = Category.objects.all()
    return render(request, 'library/update_book.html', {'book': book, 'categories': categories})

@login_required
def delete_book(request, book_id):
    if not is_librarian(request.user):
        return HttpResponse("Not allowed", status=403)
    book = get_object_or_404(Book, id=book_id)
    book.delete()
    return redirect('librarian-dashboard')

@login_required
def user_dashboard(request):
    books = Book.objects.all()
    return render(request, 'user_dashboard.html', {'books': books})

@login_required
def borrow_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    # if already borrowed, do nothing
    if book.status == "borrowed":
        return redirect('user-dashboard')
    book.status = "borrowed"
    book.borrowed_by = request.user
    book.save()
    return redirect('user-dashboard')

@login_required
def return_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    # only borrower can return
    if book.borrowed_by != request.user:
        return redirect('user-dashboard')
    book.status = ""
    book.borrowed_by = None
    book.save()
    return redirect('user-dashboard')
