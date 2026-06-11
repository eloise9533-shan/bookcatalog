from django.urls import path
from . import views


# 当前 app 的路由配置
urlpatterns = [
    # 首页
    path('', views.home, name='home'),

    # 图书列表页
    path('books/', views.book_list, name='book_list'),

    # 图书详情页
    path('books/<int:book_id>/', views.book_detail, name='book_detail'),

    # 添加图书页
    path('books/add/', views.add_book, name='add_book'),

    # 编辑图书页
    path('books/<int:book_id>/edit/', views.edit_book, name='edit_book'),

    # 删除图书页
    path('books/<int:book_id>/delete/', views.delete_book, name='delete_book'),

    # 作者列表页
    path('authors/', views.author_list, name='author_list'),

    # 添加作者页
    path('authors/add/', views.add_author, name='add_author'),

    # 分类列表页
    path('categories/', views.category_list, name='category_list'),

    # 添加分类页
    path('categories/add/', views.add_category, name='add_category'),
]
