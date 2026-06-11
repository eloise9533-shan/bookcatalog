from datetime import date
from io import BytesIO
from tempfile import mkdtemp
from shutil import rmtree

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Author, Book, BookDetail, Category


TEST_MEDIA_ROOT = mkdtemp()


@override_settings(MEDIA_ROOT=TEST_MEDIA_ROOT)
class CatalogViewsTests(TestCase):
    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        rmtree(TEST_MEDIA_ROOT, ignore_errors=True)

    def setUp(self):
        self.author = Author.objects.create(
            name='Author One',
            birth_date=date(1980, 1, 1),
        )
        self.category = Category.objects.create(name='Programming')

    # 创建测试图片
    def make_test_image(self, name='cover.jpg', size=(100, 150), color='navy'):
        buffer = BytesIO()
        image = Image.new('RGB', size, color=color)
        image.save(buffer, format='JPEG')
        buffer.seek(0)

        return SimpleUploadedFile(
            name=name,
            content=buffer.getvalue(),
            content_type='image/jpeg',
        )

    # 新增图书
    def test_add_book_creates_detail_record(self):
        response = self.client.post(reverse('add_book'), {
            'title': 'Django Basics',
            'cover': self.make_test_image(),
            'price': '19.99',
            'publish_date': '2025-06-01',
            'is_available': 'on',
            'level': 'beginner',
            'author': self.author.id,
            'categories': [self.category.id],
            'isbn': '9781234567890',
            'pages': 240,
            'summary': 'Introductory Django guide.',
        })

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Book.objects.count(), 1)
        self.assertEqual(BookDetail.objects.count(), 1)

        book = Book.objects.get()
        self.assertTrue(book.cover.name.startswith('covers/'))
        self.assertEqual(book.detail.isbn, '9781234567890')
        self.assertEqual(book.categories.first(), self.category)

    # 编辑图书
    def test_edit_book_updates_book_and_detail(self):
        book = Book.objects.create(
            title='Old Title',
            price='10.00',
            publish_date=date(2024, 1, 1),
            is_available=True,
            level='beginner',
            author=self.author,
        )
        book.categories.add(self.category)
        BookDetail.objects.create(
            book=book,
            isbn='1111111111111',
            pages=100,
            summary='Old summary',
        )

        response = self.client.post(reverse('edit_book', args=[book.id]), {
            'title': 'New Title',
            'cover': self.make_test_image(name='updated.jpg', color='green'),
            'price': '29.99',
            'publish_date': '2025-01-10',
            'level': 'advanced',
            'author': self.author.id,
            'categories': [self.category.id],
            'isbn': '2222222222222',
            'pages': 320,
            'summary': 'Updated summary',
        })

        self.assertEqual(response.status_code, 302)

        book.refresh_from_db()
        self.assertEqual(book.title, 'New Title')
        self.assertFalse(book.is_available)
        self.assertEqual(book.level, 'advanced')
        self.assertTrue(book.cover.name.startswith('covers/'))
        self.assertEqual(book.detail.pages, 320)
        self.assertEqual(book.detail.summary, 'Updated summary')
