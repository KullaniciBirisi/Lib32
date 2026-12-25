from django.http import HttpResponse
from django.http import JsonResponse
from django.template import loader
from django.db.models import Q
from .models import Book

    
def home_page(request):
    lib_book = Book.objects.all().values()
    template = loader.get_template('home_page.html')
    
    context = {
        'lib_book' : lib_book,
        }
    
    return HttpResponse(template.render(context, request))

def filter_book(request):
    b_filter = request.GET.get("filter")
    lib_book = Book.objects.all()
    
    if b_filter:
        lib_filter_books = lib_book.filter(
            Q(name__icontains = b_filter) | Q(author__icontains = b_filter) | Q(publishing_house__icontains = b_filter)
            )
    
    print(lib_filter_books)
    
    data = []
    
    for lib_filter_book in lib_filter_books:
        print(lib_filter_book)
        
        data.append({
            "slug": lib_filter_book.slug,
            "name": lib_filter_book.name,
            "author": lib_filter_book.author,
            "publishing_house": lib_filter_book.publishing_house,
            "page_count": lib_filter_book.page_count,
            "is_borrowed": lib_filter_book.is_borrowed,
        })
    
    return JsonResponse({"books" : data})

def book_details(request, slug):
    lib_book = Book.objects.get(slug = slug)
    template = loader.get_template('book_info.html')
    
    context = {
        'lib_book' : lib_book,
        }
    
    return HttpResponse(template.render(context, request))

def error_page(request):
    template = loader.get_template('404.html')
    lib_links = ['books/']
    
    context = {
        'lib_links' : lib_links,
        }
    
    return HttpResponse(template.render(context, request))