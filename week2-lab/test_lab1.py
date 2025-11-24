"""Simple script to test Lab 1 functionality."""
from src.client import GoogleBooksClient
from src.parse import parse_books_response, deduplicate_books


def main():
    """Test the client and parser."""
    print("=" * 60)
    print("Lab 1 Test: Searching for Python books")
    print("=" * 60)

    # Create client
    with GoogleBooksClient(timeout=10, max_retries=3) as client:
        # Search for books
        response = client.search("python programming", max_results=5)

        if response is None:
            print("❌ Failed to fetch data")
            return

        # Parse response
        books = parse_books_response(response)
        books = deduplicate_books(books)

        print(f"\n✅ Found {len(books)} books:\n")

        for i, book in enumerate(books, 1):
            print(f"{i}. {book.title}")
            print(f"   Authors: {book.authors_str}")
            print(f"   Published: {book.published_date or 'Unknown'}")
            print(f"   Pages: {book.page_count or 'Unknown'}")
            print(f"   Categories: {book.categories_str}")
            print()


if __name__ == "__main__":
    main()