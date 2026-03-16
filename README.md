# book-recommendation-
# 📚 Book Recommendation System - Real Data Edition

A complete book recommendation system using **real datasets** from Goodbooks-10k (10,000+ books) and Open Library API (20M+ books). Recommends your next book based on **3 books you've read** using **TF-IDF + Cosine Similarity**.

## ✨ Features

- 📖 **10,000+ Real Books** - Goodbooks-10k dataset with metadata, ratings, descriptions
- 🔍 **Smart ML Algorithm** - TF-IDF vectorization + Cosine Similarity
- 🌐 **Open Library Fallback** - 20M+ books via free API (no download needed)
- 🔄 **Hybrid Approach** - Combines local data + API for best results
- ⚡ **Instant Recommendations** - <1 second after first load
- 📊 **Real Ratings** - Average ratings and review counts
- 🎯 **Easy CLI** - Simple command-line interface
- 💼 **Portfolio-Ready** - Production-quality code

## 🚀 Quick Start (3 Options)

### **Option 1: Goodbooks-10k (Recommended)**
```bash
# 1. Download dataset (5 min)
# https://www.kaggle.com/datasets/zygmunt/goodbooks-10k
# Extract books.csv to data/ folder

# 2. Install dependencies
pip install -r requirements-real.txt

# 3. Run
python main.py
```

### **Option 2: Open Library API (No Download)**
```bash
# No file download needed!
pip install requests pandas
# Use OpenLibraryRecommender in code
python main.py
```

### **Option 3: Hybrid (Production-Ready)**
```bash
pip install -r requirements-real.txt
python main.py  # Uses fastest available data source
```

## 📊 Example Output

```
📚 BOOK RECOMMENDATIONS FOR YOU 📚
======================================================================

📖 Your books:
   1. Python Crash Course
   2. Atomic Habits
   3. Thinking, Fast and Slow

1. The Pragmatic Programmer
   Author: Andrew Hunt
   Rating: 4.45/5.0 (2,456 ratings)
   Match Score: 87.23%

2. Clean Code
   Author: Robert C. Martin
   Rating: 4.35/5.0 (1,890 ratings)
   Match Score: 82.15%

3. Code Complete
   Author: Steve McConnell
   Rating: 4.32/5.0 (1,567 ratings)
   Match Score: 79.43%

4. Refactoring
   Author: Martin Fowler
   Rating: 4.28/5.0 (1,234 ratings)
   Match Score: 76.89%

5. Design Patterns
   Author: Erich Gamma
   Rating: 4.41/5.0 (1,789 ratings)
   Match Score: 74.56%
```

## 📈 How It Works

```
Your 3 Books
     ↓
Convert descriptions to numbers (TF-IDF)
     ↓
Calculate similarity with ALL 10,000 books
     ↓
Average similarity scores
     ↓
Return top 5 recommendations
```

## 💻 Usage

### **Basic Usage (Goodbooks Dataset)**

```python
from src.recommender_real_data import GoodbooksRecommender

# Initialize with dataset
recommender = GoodbooksRecommender('data/books.csv')

# Your favorite books
my_books = [
    "Python Crash Course", 
    "Atomic Habits", 
    "1984"
]

# Get recommendations
recommendations = recommender.recommend(
    my_books, 
    num_recommendations=5
)

# Display results
for book in recommendations:
    print(f"{book['title']} - {book['avg_rating']:.1f}/5.0")
    print(f"  Match: {book['similarity_score']:.1%}")
```

### **API Usage (No Download)**

```python
from src.recommender_real_data import OpenLibraryRecommender

api = OpenLibraryRecommender()

# Search books
results = api.search_books("Python Programming", limit=10)

# Get similar books
similar = api.get_similar_books("The Great Gatsby", num_recommendations=5)
```

### **Hybrid Usage (Recommended)**

```python
from src.recommender_real_data import HybridRecommender

# Automatically uses best available source
hybrid = HybridRecommender(use_local=True)

recommendations = hybrid.recommend(my_books)
```

## 📁 Project Structure

```
book-recommendation-system/
│
├── data/
│   └── books.csv              # Goodbooks dataset (download from Kaggle)
│
├── src/
│   └── recommender_real_data.py  # Core engine (3 classes)
│
├── main.py                     # Entry point & examples
├── requirements-real.txt       # Dependencies
├── README.md                   # This file
└── docs/                       # Full documentation
    ├── INDEX.md               # Navigation guide
    ├── decision-guide.md      # Choose your approach
    ├── first-30-minutes.md    # Quick start
    └── real-data-setup.md     # Detailed guide
```

## 🛠️ Installation

### **Prerequisites**
- Python 3.7+
- pip
- 200MB free space (for dataset)

### **Step-by-Step**

```bash
# 1. Clone or download project
git clone https://github.com/YOUR_USERNAME/book-recommendation-system.git
cd book-recommendation-system

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Mac/Linux
# venv\Scripts\activate    # Windows

# 3. Install dependencies
pip install -r requirements-real.txt

# 4. Download dataset (optional)
# https://www.kaggle.com/datasets/zygmunt/goodbooks-10k
# Extract books.csv → data/ folder

# 5. Run!
python main.py
```

## 📊 Dataset Details

### **Goodbooks-10k Dataset**
| Field | Description |
|-------|-------------|
| **Books** | 10,000 |
| **Users** | 53,000+ |
| **Ratings** | 6 million |
| **Size** | ~100 MB |
| **Fields** | title, author, description, avg_rating, ratings_count |
| **Download** | [Kaggle](https://www.kaggle.com/datasets/zygmunt/goodbooks-10k) |

### **Open Library API**
| Feature | Details |
|---------|---------|
| **Books** | 20M+ |
| **Auth** | None needed |
| **Rate Limit** | Unlimited |
| **URL** | https://openlibrary.org/search.json |
| **Setup** | Instant |

## 🔧 Troubleshooting

| Issue | Solution |
|-------|----------|
| `FileNotFoundError: data/books.csv` | Download from Kaggle, extract to `data/` |
| `ModuleNotFoundError: sklearn` | `pip install scikit-learn` |
| **Slow first run** (~30-60 sec) | Normal - calculating similarity matrix (one-time) |
| **Book not found** | Check exact title spelling |
| **API timeout** | Check internet, or use local dataset |
| **Memory error** | Close other apps, or use Open Library API |

## 🎯 Use Cases

- 📖 **Personal Reading** - Get tailored suggestions
- 🎓 **Learning ML** - Understand recommendation systems
- 💼 **Portfolio** - Impress employers with real project
- 🔧 **Web Apps** - Integrate into Flask/Django
- 📊 **Data Analysis** - Explore book trends

## 🚀 Advanced Features

### **Web Interface (Flask)**
```python
from flask import Flask, jsonify
app = Flask(__name__)
recommender = HybridRecommender()

@app.route('/recommend', methods=['POST'])
def recommend():
    books = request.json['books']
    return jsonify(recommender.recommend(books))
```

### **Collaborative Filtering**
```python
# Use ratings.csv for user-based recommendations
from sklearn.neighbors import NearestNeighbors
# Coming soon!
```

### **Genre Filtering**
```python
recommendations = recommender.recommend(
    my_books,
    genre_filter="Science Fiction"
)
```

## 📈 Performance

| Operation | Time | Memory |
|-----------|------|--------|
| **First load** | 30-60 sec | 1-2 GB |
| **Recommendations** | <1 sec | <100 MB |
| **API search** | 2-5 sec | <50 MB |

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

MIT License - Feel free to use for learning and projects!

## 🙏 Acknowledgments

- **Goodbooks Dataset** - [Kaggle](https://www.kaggle.com/datasets/zygmunt/goodbooks-10k)
- **Open Library** - [Internet Archive](https://openlibrary.org/)
- **scikit-learn** - Machine Learning Library
- **Pandas** - Data Processing

## 📚 Resources

- **Goodbooks Dataset**: https://www.kaggle.com/datasets/zygmunt/goodbooks-10k
- **Open Library API**: https://openlibrary.org/developers/api
- **TF-IDF Explained**: https://scikit-learn.org/stable/modules/feature_extraction.html
- **Cosine Similarity**: https://en.wikipedia.org/wiki/Cosine_similarity

***

## 🎓 Learning Outcomes

After this project, you'll understand:

**Technical Skills:**
- ✅ TF-IDF vectorization
- ✅ Cosine similarity algorithm
- ✅ Content-based recommendation systems
- ✅ API integration
- ✅ Python data processing

**Professional Skills:**
- ✅ Portfolio-worthy ML project
- ✅ GitHub deployment
- ✅ Production code structure
- ✅ Virtual environments
- ✅ Dependency management

***

## 🎯 Next Steps

1. **Run it now** → `python main.py`
2. **Customize** → Edit book titles in `main.py`
3. **Deploy** → Push to GitHub
4. **Enhance** → Add web interface
5. **Share** → Add to portfolio

***

# 📚 Smart Book Recommender

An AI-powered book recommendation system using machine learning (TF-IDF + Cosine Similarity) and real data from Open Library API (20M+ books).

![App Screenshot](https://your-screenshot-url-here.png)

## ✨ Features

- 🤖 **Machine Learning**: TF-IDF vectorization + Cosine Similarity
- 🌐 **Real Data**: Open Library API with 20M+ books
- 🎨 **Beautiful Web UI**: Built with Streamlit
- ⚡ **Instant Recommendations**: Get personalized book suggestions
- 📥 **Download Results**: Save recommendations as CSV

## 🚀 Quick Start

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/book-recommendation-system.git
cd book-recommendation-system

# Setup environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements-real.txt

# Run web app
streamlit run app.py

**Happy Reading! 📖✨**

***

*Created: December 2025 | Updated: February 2026*  
<br>
Auther - Code Mann 

