import requests
import time
from typing import List, Dict

class OpenLibraryRecommender:
    BASE_URL = "https://openlibrary.org/search.json"
    
    def __init__(self):
        print("Connecting to Open Library...")
    
    def search_books(self, query: str, limit: int = 10) -> List[Dict]:
        if not query or not query.strip():
            return []
            
        params = {
            'q': query.strip(),
            'limit': limit,
            'fields': 'title,author_name,ratings_average,ratings_count,first_publish_year,subject,key'
        }
        
        try:
            response = requests.get(self.BASE_URL, params=params, timeout=15)
            response.raise_for_status()
            data = response.json()
            
            books = []
            for doc in data.get('docs', []):
                books.append({
                    'title': doc.get('title', 'Unknown'),
                    'author': ', '.join(doc.get('author_name', ['Unknown'])),
                    'avg_rating': doc.get('ratings_average') or 0,
                    'ratings_count': doc.get('ratings_count') or 0,
                    'year': doc.get('first_publish_year'),
                    'subjects': doc.get('subject', [])[:5],
                    'key': doc.get('key')
                })
            return books
            
        except Exception as e:
            print(f"Error: {e}")
            return []
    
    def get_similar_books(self, title: str, num_recommendations: int = 5) -> List[Dict]:
        results = self.search_books(title, limit=1)
        if not results:
            return []
        
        book = results[0]
        subjects = book.get('subjects', [])
        
        recommendations = []
        for subject in subjects[:3]:
            similar = self.search_books(subject, limit=3)
            for b in similar:
                if b['title'].lower() != title.lower():
                    recommendations.append(b)
                if len(recommendations) >= num_recommendations:
                    break
            if len(recommendations) >= num_recommendations:
                break
        
        return recommendations[:num_recommendations]
