from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.forms import UserCreationForm
from .models import Product, Category, Review

def home(request):
    q = request.GET.get('q', '')
    if q:
        products = Product.objects.filter(name__icontains=q)
    else:
        products = Product.objects.all()
    categories = Category.objects.all()
    return render(request, 'home.html', {'products': products, 'q': q, 'categories': categories})

def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    reviews = Review.objects.filter(product=product).order_by('-id')
    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('login')
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')
        if rating and comment:
            Review.objects.create(product=product, user=request.user, rating=int(rating), comment=comment)
        return redirect('product_detail', id=id)
    return render(request, 'product_detail.html', {'product': product, 'reviews': reviews})

def register(request):
    if request.method== 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid:
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
        return render(request, 'register.html', {'form':form})
    
def cart(request):
    return render(request, 'cart.html')

def category_products(request, id):
    category = get_object_or_404(Category, id=id)
    products = Product.objects.filter(category=category)
    return render(request, 'category.html', {'category': category, 'products': products})

def wishlist_page(request):
    return render(request, 'wishlist.html')

def compare_add(request, id):
    product = get_object_or_404(Product, id=id)
    compare = request.session.get('compare', [])
    if id not in compare and len(compare) < 3:
        compare.append(id)
        request.session['compare'] = compare
    return redirect(request.META.get('HTTP_REFERER', '/'))


def compare_page(request):
    compare_ids = request.session.get('compare', [])
    products = Product.objects.filter(id__in=compare_ids)
    return render(request, 'compare.html', {'products': products})


def compare_remove(request, id):
    compare = request.session.get('compare', [])
    if id in compare:
        compare.remove(id)
        request.session['compare'] = compare
    return redirect('compare_page')

def review_delete(request, id):
    review = get_object_or_404(Review, id=id)
    product_id = review.product.id
    if request.user == review.user or request.user.is_staff:
        review.delete()
    return redirect('product_detail', id=product_id)