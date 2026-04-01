from django import forms
from django.contrib.auth.models import User

from .models import BlogPost, CartItem, Comment, Product, Review


class SignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')


class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ('title', 'category', 'tags', 'lead', 'cover_image', 'body', 'meta_title', 'meta_description', 'is_published')
        widgets = {
            'body': forms.Textarea(attrs={'rows': 14, 'class': 'rich-editor'}),
            'lead': forms.Textarea(attrs={'rows': 3}),
            'tags': forms.CheckboxSelectMultiple(),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ('title', 'category', 'description', 'price_uah', 'preview', 'status')


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)


class CartItemForm(forms.ModelForm):
    class Meta:
        model = CartItem
        fields = ('quantity',)


class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ('rating', 'text')
