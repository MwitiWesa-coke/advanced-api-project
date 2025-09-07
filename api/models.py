from django.db import models

class Author(models.Model):
    """
    Author model:
    Stores author details. Each author can have many books.
    """

    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Book(models.Model):
    """
    Book model:
    Stores book details. Each book is linked to a single Author.
    """

    title  = models.CharField(max_length=255)
    publication_year = models.IntegerField()
    author = models.ForeignKey(Author, related_name="books", on_delete=models.CASCADE)

    def __str__(self):
        return self.title