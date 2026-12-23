from django.shortcuts import render, redirect

from django.db.models import Count # count လုပ်ဖို့တွက် import လာလုပ်စော်

from django.db.models import Q # search လုပ်ဖို့တွက် Q ကို import လာလုပ်စော်

from django.contrib.auth.decorators import login_required

from .models import News, Category, Author, Contact
from .forms import ContactForm



# Create your views here.

# Home page
def home(request):

    book1 = News.objects.filter(id=8).first()  # book 3ခု animation အတွက်
    book2 = News.objects.filter(id=41).first()
    book3 = News.objects.filter(id=15).first()

    home_category = Category.objects.all()
    home_category = Category.objects.annotate( total_books = Count('books') ) # Books count စော်

    populars = News.objects.all().order_by('current_date')[:5]
    recentlies = News.objects.all().order_by('-id')[:5]

    categories = Category.objects.all()
    context = {
        'book1': book1,
        'book2': book2,
        'book3': book3,
        
        'home_category': home_category,

        'populars': populars,
        'recentlies': recentlies,

        'categories': categories,
    }
    return render(request, 'pages/home.html', context)


# Book page
def book(request):
    all_books = News.objects.all().order_by('-id')
    categories = Category.objects.all()
    context = {
        'all_books': all_books,
        'categories': categories,
    }
    return render(request, 'pages/book.html', context)




# Contact page
def contact(request):
    
    categories = Category.objects.all()
    form = ContactForm()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('contact')

    context = {
            'categories': categories,
            'form': form,
        }
    return render(request, 'pages/contact.html', context)




# Author page
def author(request):
    authors = Author.objects.all()
    categories = Category.objects.all()
    context = {
        'authors': authors,
        'categories': categories,
    }
    return render(request, 'pages/author.html', context)
# Author Book Page
def author_book(request, author_id):

    author = Author.objects.get( id = author_id )
    news_in_authors = News.objects.filter(authors = author )

    categories = Category.objects.all()
    context = {
        'author': author,
        'news_in_authors': news_in_authors,
        'categories': categories,
    }
    return render(request, 'pages/author_book.html', context)




# Show with click page
def view_detail(request, id):
    views_details = News.objects.get( id = id )
    categories = Category.objects.all().order_by('-created_at')
    context = {
        'views_details': views_details,
        'categories': categories
    }
    return render(request, 'pages/view_detail.html', context)




# Login page
def login(request):
    categories = Category.objects.all()
    context = {
            'categories': categories,
        }
    return render(request, 'pages/login.html', context)





# Dropdown categories
def dropdown(request, category_id):
    categories = Category.objects.all()

    category = Category.objects.get( id = category_id )
    news = News.objects.filter( category = category ).order_by('-current_date')[:10]
    context = {
        'categories': categories,
        'category': category,
        'news': news
    }
    return render(request, 'pages/dropdown.html', context)





# Search box
def search(request):
    categories = Category.objects.all()
    search = request.GET.get('search', '').strip()

    if search:
        news_results = News.objects.filter(
            Q(title__icontains=search) |
            Q(author__icontains=search) |
            Q(type__icontains=search)
        ).order_by('-current_date')
    else:
        news_results = News.objects.none()

    context = {
        'categories': categories,
        'search': search,
        'news_results': news_results,
    }
    return render(request, 'pages/search.html', context)
