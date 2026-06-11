from django import forms
from .models import Author, Book, BookDetail, Category

# 图书表单
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        # 输入字段的顺序
        fields = [
            'title',
            'cover',
            'price',
            'publish_date',
            'is_available',
            'level',
            'author',
            'categories',
        ]

        # 输入字段的标签
        labels = {
            'title': 'Title',
            'cover': 'Cover',
            'price': 'Price',
            'publish_date': 'Published',
            'is_available': 'Available',
            'level': 'Level',
            'author': 'Author',
            'categories': 'Categories',
        }

        # 输入控件的显示方式
        widgets = {
            'publish_date': forms.DateInput(attrs={'type': 'date'}),
            'categories': forms.CheckboxSelectMultiple(),
        }

    # 防止价格为负数
    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError('Enter a price greater than 0.')

        return price

    # 防止标题为空格
    def clean_title(self):
        title = self.cleaned_data['title'].strip()

        if not title:
            raise forms.ValidationError('Enter a title.')

        return title

# 图书详情表单
class BookDetailForm(forms.ModelForm):
    class Meta:
        model = BookDetail
        fields = ['isbn', 'pages', 'summary']
        labels = {
            'isbn': 'ISBN',
            'pages': 'Pages',
            'summary': 'Summary',
        }
        widgets = {
            'summary': forms.Textarea(attrs={'rows': 4}),
        }

# 作者表单
class AuthorForm(forms.ModelForm):
    class Meta:
        model = Author
        fields = ['name', 'birth_date']
        labels = {
            'name': 'Author name',
            'birth_date': 'Birth date',
        }
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }

    # 防止作者姓名为空格
    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if not name:
            raise forms.ValidationError('Enter an author name.')

        return name

# 分类表单
class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']
        labels = {
            'name': 'Category name',
        }

    def clean_name(self):
        name = self.cleaned_data['name'].strip()

        if not name:
            raise forms.ValidationError('Enter a category name.')

        return name
