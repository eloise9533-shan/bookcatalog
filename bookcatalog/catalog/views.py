from django.db.models import Count
from django.db import transaction
from django.shortcuts import render, get_object_or_404, redirect

from .forms import AuthorForm, BookDetailForm, BookForm, CategoryForm
from .models import Author, Book, Category


# 首页： 显示图书、作者、分类的数量
def home(request):
    books_count = Book.objects.count()
    authors_count = Author.objects.count()
    categories_count = Category.objects.count()

    return render(request, 'catalog/home.html', {
        'books_count': books_count,
        'authors_count': authors_count,
        'categories_count': categories_count,
    })

# 图书列表页： 显示所有图书
def book_list(request):
    books = Book.objects.all().order_by('-id')

    return render(request, 'catalog/book_list.html', {
        'books': books
    })

# 图书详情页： 显示图书详情
def book_detail(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    detail = getattr(book, 'detail', None)

    return render(request, 'catalog/book_detail.html', {
        'book': book,
        'detail': detail,
    })

# 添加图书页： 新增图书
def add_book(request):
    if request.method == 'POST':
        book_form = BookForm(request.POST, request.FILES)
        detail_form = BookDetailForm(request.POST)

        if book_form.is_valid() and detail_form.is_valid():
            with transaction.atomic():
                book = book_form.save()
                detail = detail_form.save(commit=False)
                detail.book = book
                detail.save()

            return redirect('book_detail', book_id=book.id)
    else:
        book_form = BookForm()
        detail_form = BookDetailForm()

    return render(request, 'catalog/add_book.html', {
        'book_form': book_form,
        'detail_form': detail_form,
        'page_title': 'New Book',
        'submit_label': 'Save',
    })

# 作者列表页： 显示所有作者
def author_list(request):
    authors = Author.objects.annotate(book_count=Count('books')).order_by('name')

    return render(request, 'catalog/author_list.html', {
        'authors': authors
    })

# 分类列表页： 显示所有分类
def category_list(request):
    categories = Category.objects.annotate(book_count=Count('books', distinct=True)).order_by('name')

    return render(request, 'catalog/category_list.html', {
        'categories': categories
    })

# 添加作者
def add_author(request):
    if request.method == 'POST':
        form = AuthorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('author_list')
    else:
        form = AuthorForm()

    return render(request, 'catalog/add_author.html', {
        'form': form
    })

# 新增分类
def add_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('category_list')
    else:
        form = CategoryForm()

    return render(request, 'catalog/add_category.html', {
        'form': form
    })

# 编辑图书
def edit_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    detail = getattr(book, 'detail', None)

    if request.method == 'POST':
        book_form = BookForm(request.POST, request.FILES, instance=book)
        detail_form = BookDetailForm(request.POST, instance=detail)

        if book_form.is_valid() and detail_form.is_valid():
            with transaction.atomic():
                book = book_form.save()
                detail = detail_form.save(commit=False)
                detail.book = book
                detail.save()

            return redirect('book_detail', book_id=book.id)
    else:
        book_form = BookForm(instance=book)
        detail_form = BookDetailForm(instance=detail)

    return render(request, 'catalog/add_book.html', {
        'book_form': book_form,
        'detail_form': detail_form,
        'page_title': f'Edit {book.title}',
        'submit_label': 'Update',
        'book': book,
    })

# 删除图书
def delete_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'catalog/delete_book.html', {
        'book': book
    })
