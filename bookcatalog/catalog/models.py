from django.db import models

# 作者
class Author(models.Model):
    name = models.CharField(max_length=100)
    birth_date = models.DateField()

    class Meta:
        verbose_name = 'Author'
        verbose_name_plural = 'Authors'

    def __str__(self):
        return self.name

# 图书分类
class Category(models.Model):
    name = models.CharField(max_length=100)

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

# 图书：标题、封面、价格、出版日期、是否可借、难度等级、作者关系、分类关系
class Book(models.Model):
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ]

    title = models.CharField(max_length=200)
    cover = models.ImageField(upload_to='covers/', blank=True, null=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    publish_date = models.DateField()
    is_available = models.BooleanField(default=True)
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    author = models.ForeignKey(
        Author,
        on_delete=models.CASCADE,
        related_name='books'
    )
    categories = models.ManyToManyField(
        Category,
        related_name='books'
    )

    class Meta:
        verbose_name = 'Book'
        verbose_name_plural = 'Books'

    def __str__(self):
        return self.title

# 图书详情：图书关系、ISBN、页数、简介
class BookDetail(models.Model):
    book = models.OneToOneField(
        Book,
        on_delete=models.CASCADE,
        related_name='detail'
    )
    isbn = models.CharField(max_length=20)
    pages = models.PositiveIntegerField()
    summary = models.TextField()

    class Meta:
        verbose_name = 'Book Detail'
        verbose_name_plural = 'Book Details'

    def __str__(self):
        return f"Details for {self.book.title}"
