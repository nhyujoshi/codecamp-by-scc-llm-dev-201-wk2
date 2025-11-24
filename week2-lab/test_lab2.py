"""Test Lab 2: Database and caching."""
from src.client import GoogleBooksClient
from src.parse import parse_books_response
from src.database import Database
from src.config import Config
import time


def main():
    """Test database and caching."""
    config = Config()

    print("=" * 60)
    print("Lab 2 Test: Database-backed caching")
    print("=" * 60)

    # Initialize database
    print("\n1. Initializing database...")
    with Database(config.DATABASE_URL) as db:
        db.init_schema()
        print("✅ Database schema created")

        # Create client
        with GoogleBooksClient() as client:
            query = "machine learning"

            # First request (cache miss)
            print(f"\n2. First request for '{query}' (should hit API)...")
            start = time.time()
            response = client.search_with_cache(
                query,
                max_results=5,
                cache_db=db,
                cache_ttl=300
            )
            first_duration = time.time() - start

            if response:
                books = parse_books_response(response)
                print(f"✅ Found {len(books)} books in {first_duration:.2f}s")

                # Store books in database
                for book in books:
                    db.insert_book(book)
                print(f"✅ Stored {len(books)} books in database")

            # Second request (cache hit)
            print(f"\n3. Second request for '{query}' (should hit cache)...")
            start = time.time()
            response = client.search_with_cache(
                query,
                max_results=5,
                cache_db=db,
                cache_ttl=300
            )
            second_duration = time.time() - start

            if response:
                print(f"✅ Retrieved from cache in {second_duration:.2f}s")
                print(f"⚡ Speed-up: {first_duration/second_duration:.1f}x faster!")

            # Show stats
            print("\n4. Database statistics:")
            stats = db.get_stats()
            print(f"   Total books: {stats['total_books']}")
            print(f"   Cached responses: {stats['cached_responses']}")
            print(f"   Expired cache: {stats['expired_cache_entries']}")

            # Test search
            print(f"\n5. Searching database for '{query}'...")
            db_books = db.search_books(query, limit=3)
            print(f"✅ Found {len(db_books)} books in local database")
            for book in db_books:
                print(f"   - {book.title} by {book.authors_str}")


if __name__ == "__main__":
    main()