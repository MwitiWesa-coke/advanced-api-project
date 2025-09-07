from rest_framework import serializers
from .models import Author, Book
import datetime

class BookSerializer(serializers.ModelSerializer):
    """
    BookSerializer:
    Serializes validation to prevent future publication_year values.
    """

    class Meta:
        model = Book
        fields  = '__all__'

    def validate_publication_year(self, value):
        current_year = datetime.date.today().current_year
        if value > current_year:
            raise serializers.ValidationError("Publication year cannot be in the future.")
        return value

class AuthorSerializer(serializers.ModelSerializer):
    """
    AuthorSerializer:
    Serializes Author model with nested BookSerializer.
    Shows all books belonging to an author.
    """

    books = BookSerializer(many=True, read_only=True)

    class Meta:
        model = Author
        fields = ['id', 'name', 'books']