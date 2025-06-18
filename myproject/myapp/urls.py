from django.urls import path
# from .views import BookDetail, Register, BookListCreate 
from .views import BookListCreate, BookDeatail, Register

urlpatterns = [
    path('books/', BookListCreate.as_view(), name="book-list-create"),
    path('books/<int:pk>/', BookDeatail.as_view(), name="book-detail"),
    path('register/', Register.as_view(), name="register"),
]