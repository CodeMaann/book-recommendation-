import sys
sys.path.insert(0, 'src')

from recommender_real_data import OpenLibraryRecommender
import time

def main():
    print("=" * 60)
    print("BOOK RECOMMENDATION SYSTEM")
    print("=" * 60)
    
    api = OpenLibraryRecommender()
    
    my_books = [
        "The Great Gatsby",
        "1984", 
        "Harry Potter"
    ]
    
    print("\nYour books:")
    for i, book in enumerate(my_books, 1):
        print(f"  {i}. {book}")
    
    print("\nSearching for recommendations...\n")
    
    recommendations = []
    for book in my_books:
        print(f"Finding similar to '{book}'...")
        recs = api.get_similar_books(book, num_recommendations=2)
        recommendations.extend(recs)
        print(f"  Found {len(recs)} books")
        time.sleep(0.5)
    
    # Remove duplicates
    seen = set()
    unique_recs = []
    for rec in recommendations:
        title = rec.get('title', '')
        if title and title not in seen:
            seen.add(title)
            unique_recs.append(rec)
    
    unique_recs.sort(key=lambda x: x.get('avg_rating', 0) or 0, reverse=True)
    
    print("\n" + "=" * 60)
    print("TOP RECOMMENDATIONS")
    print("=" * 60)
    
    if not unique_recs:
        print("No recommendations found.")
    else:
        for i, book in enumerate(unique_recs[:5], 1):
            print(f"\n{i}. {book.get('title', 'Unknown')}")
            print(f"   Author: {book.get('author', 'Unknown')}")
            rating = book.get('avg_rating', 0)
            if rating:
                print(f"   Rating: {rating:.2f}/5.0")
    
    print("\nDone!")
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
