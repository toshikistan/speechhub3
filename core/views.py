from decimal import Decimal

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BlogPostForm, CommentForm, ProductForm, ReviewForm, SignUpForm
from .models import (
    BlogPost,
    Cart,
    CartItem,
    Comment,
    Order,
    OrderItem,
    Payment,
    Product,
    ProductCategory,
    Profile,
    Review,
)


def home(request):
    posts = BlogPost.objects.filter(is_published=True).order_by('-created_at')[:3]
    products = Product.objects.filter(status=Product.Status.APPROVED).order_by('-created_at')[:6]
    return render(request, 'core/home.html', {'posts': posts, 'products': products})


def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True).select_related('category', 'author').order_by('-created_at')
    q = request.GET.get('q')
    if q:
        posts = posts.filter(Q(title__icontains=q) | Q(lead__icontains=q) | Q(body__icontains=q))
    return render(request, 'core/blog_list.html', {'posts': posts, 'q': q or ''})


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    comments = post.comments.select_related('author').order_by('-created_at')
    if request.method == 'POST' and request.user.is_authenticated:
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('blog_detail', slug=post.slug)
    else:
        form = CommentForm()
    return render(request, 'core/blog_detail.html', {'post': post, 'comments': comments, 'comment_form': form})


@login_required
def post_edit(request, slug=None):
    post = get_object_or_404(BlogPost, slug=slug, author=request.user) if slug else None
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            item = form.save(commit=False)
            item.author = request.user
            item.save()
            form.save_m2m()
            return redirect('blog_detail', slug=item.slug)
    else:
        form = BlogPostForm(instance=post)
    return render(request, 'core/post_edit.html', {'form': form, 'post': post})


def product_list(request):
    products = Product.objects.filter(status=Product.Status.APPROVED).select_related('category', 'seller').annotate(avg_rating=Avg('reviews__rating')).order_by('-created_at')
    category = request.GET.get('category')
    q = request.GET.get('q')
    if category:
        products = products.filter(category__slug=category)
    if q:
        products = products.filter(Q(title__icontains=q) | Q(description__icontains=q))
    categories = ProductCategory.objects.all().order_by('name')
    return render(request, 'core/product_list.html', {'products': products, 'categories': categories, 'q': q or ''})


def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, status=Product.Status.APPROVED)
    reviews = product.reviews.select_related('author').order_by('-created_at')
    review_form = ReviewForm()
    if request.method == 'POST' and request.user.is_authenticated:
        review_form = ReviewForm(request.POST)
        if review_form.is_valid():
            review = review_form.save(commit=False)
            review.product = product
            review.author = request.user
            review.save()
            return redirect('product_detail', slug=slug)
    return render(request, 'core/product_detail.html', {'product': product, 'reviews': reviews, 'review_form': review_form})


@login_required
def product_create(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)
    if profile.role != Profile.Role.SELLER and not profile.seller_verified:
        return render(request, 'core/forbidden.html', {'message': 'Лише верифікований продавець може публікувати товари.'})
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.seller = request.user
            product.save()
            return redirect('product_detail', slug=product.slug)
    else:
        form = ProductForm()
    return render(request, 'core/product_edit.html', {'form': form})


@login_required
def add_to_cart(request, slug):
    product = get_object_or_404(Product, slug=slug, status=Product.Status.APPROVED)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        item.quantity += 1
        item.save()
    return redirect('cart_detail')


@login_required
def cart_detail(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = cart.items.select_related('product').all()
    total = sum((i.product.price_uah * i.quantity for i in items), Decimal('0.00'))
    return render(request, 'core/cart.html', {'cart': cart, 'items': items, 'total': total})


@login_required
def checkout(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    items = list(cart.items.select_related('product'))
    if not items:
        return redirect('cart_detail')
    order = Order.objects.create(buyer=request.user)
    total = Decimal('0.00')
    for item in items:
        OrderItem.objects.create(order=order, product=item.product, price=item.product.price_uah, quantity=item.quantity)
        total += item.product.price_uah * item.quantity
    order.total_amount = total
    order.save()
    Payment.objects.create(order=order, provider=Payment.Provider.MANUAL)
    cart.items.all().delete()
    return render(request, 'core/checkout.html', {'order': order})


@login_required
def cabinet(request):
    my_products = Product.objects.filter(seller=request.user).order_by('-created_at')
    my_orders = Order.objects.filter(buyer=request.user).prefetch_related('items__product').order_by('-created_at')
    return render(request, 'core/cabinet.html', {'my_products': my_products, 'my_orders': my_orders})


def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})
