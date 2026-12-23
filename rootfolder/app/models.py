from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    image_icon = models.ImageField(upload_to='image_icons/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Author(models.Model):
    name = models.CharField(max_length=50)
    image = models.ImageField(upload_to='authors_images/')
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


# Create your models here.
class News(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    authors = models.ForeignKey(Author, on_delete=models.CASCADE, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, null=True, blank=True,  related_name='books' )
    current_date = models.DateTimeField(auto_now_add=True)
    pdf_file = models.FileField(upload_to='pdfs/')
    image = models.ImageField(upload_to='news_images/')

    class Meta:
        verbose_name = 'News'
        verbose_name_plural = 'News'

    def __str__(self):
        return self.title



# Contact Us form 
class Contact(models.Model):

    GENDER_CHOICES = [
        ('', 'Select your gender'),
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=20)
    email = models.EmailField()
    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES
    )
    address = models.CharField(max_length=20)
    subject = models.CharField(max_length=50, null=True, blank=True)
    message = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)
    update_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'contact'
        verbose_name_plural = 'contacts'

    def __str__(self):
        return self.name

