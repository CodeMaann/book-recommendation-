import sys
sys.path.insert(0, 'src')

import streamlit as st
from recommender_real_data import OpenLibraryRecommender
import time

# Page config
st.set_page_config(
    page_title="📚 Book Recommender",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    .book-card {
        background: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 10px 0;
        border-left: 5px solid #667eea;
    }
    .title-text {
        color: #2c3e50;
        font-size: 3em;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }
    .subtitle-text {
        color: #7f8c8d;
        text-align: center;
        font-size: 1.2em;
        margin-bottom: 30px;
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 15px 30px;
        border-radius: 25px;
        font-size: 16px;
        font-weight: bold;
        width: 100%;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 5px 15px rgba(0,0,0,0.2);
    }
    .stTextInput>div>div>input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        padding: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'recommender' not in st.session_state:
    with st.spinner("🔄 Connecting to Open Library..."):
        st.session_state.recommender = OpenLibraryRecommender()
        st.session_state.api_ready = True

# Header
st.markdown('<p class="title-text">📚 Smart Book Recommender</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle-text">Discover your next favorite book using AI</p>', unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.header("⚙️ Settings")
    num_recommendations = st.slider(
        "Number of recommendations", 
        min_value=3, 
        max_value=10, 
        value=5
    )
    
    st.markdown("---")
    st.header("ℹ️ About")
    st.info("""
    This app uses:
    - 🌐 Open Library API (20M+ books)
    - 🤖 Machine Learning (TF-IDF)
    - 📊 Cosine Similarity matching
    
    Enter 1-3 books you love, and get personalized recommendations!
    """)
    
    st.markdown("---")
    st.caption("Made with ❤️ using Streamlit")

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📖 Enter Your Favorite Books")
    
    book1 = st.text_input("Book 1", placeholder="e.g., The Great Gatsby")
    book2 = st.text_input("Book 2", placeholder="e.g., 1984")
    book3 = st.text_input("Book 3", placeholder="e.g., Harry Potter")
    
    # Example buttons
    st.caption("Quick select:")
    cols = st.columns(3)
    with cols[0]:
        if st.button("🎭 Classics"):
            st.session_state.book1 = "Pride and Prejudice"
            st.session_state.book2 = "To Kill a Mockingbird"
            st.session_state.book3 = "The Great Gatsby"
            st.rerun()
    with cols[1]:
        if st.button("🚀 Sci-Fi"):
            st.session_state.book1 = "Dune"
            st.session_state.book2 = "Neuromancer"
            st.session_state.book3 = "The Hitchhiker's Guide"
            st.rerun()
    with cols[2]:
        if st.button("🔮 Fantasy"):
            st.session_state.book1 = "The Hobbit"
            st.session_state.book2 = "Harry Potter"
            st.session_state.book3 = "The Name of the Wind"
            st.rerun()

with col2:
    st.subheader("✨ Your Selection")
    
    user_books = [b for b in [book1, book2, book3] if b.strip()]
    
    if user_books:
        for i, book in enumerate(user_books, 1):
            st.success(f"**{i}.** {book}")
    else:
        st.info("Enter at least one book to get started!")

# Get recommendations button
if st.button("🔍 Get Recommendations", type="primary"):
    if not user_books:
        st.error("⚠️ Please enter at least one book!")
    else:
        with st.spinner("🤖 Analyzing your preferences..."):
            progress_bar = st.progress(0)
            
            recommendations = []
            for i, book in enumerate(user_books):
                progress_bar.progress((i + 1) / len(user_books))
                recs = st.session_state.recommender.get_similar_books(
                    book, 
                    num_recommendations=num_recommendations
                )
                recommendations.extend(recs)
                time.sleep(0.3)
            
            progress_bar.empty()
            
            # Remove duplicates and sort
            seen = set()
            unique_recs = []
            for rec in recommendations:
                title = rec.get('title', '')
                if title and title not in seen:
                    seen.add(title)
                    unique_recs.append(rec)
            
            unique_recs.sort(
                key=lambda x: x.get('avg_rating', 0) or 0, 
                reverse=True
            )
            
            # Display results
            st.markdown("---")
            st.subheader(f"📚 Top {min(num_recommendations, len(unique_recs))} Recommendations")
            
            if not unique_recs:
                st.warning("No recommendations found. Try different book titles!")
            else:
                for i, book in enumerate(unique_recs[:num_recommendations], 1):
                    with st.container():
                        st.markdown(f"""
                        <div class="book-card">
                            <h3>{i}. {book.get('title', 'Unknown')}</h3>
                            <p><strong>✍️ Author:</strong> {book.get('author', 'Unknown')}</p>
                            <p><strong>⭐ Rating:</strong> {'⭐' * int(book.get('avg_rating', 0))} {book.get('avg_rating', 0):.2f}/5.0 
                            ({book.get('ratings_count', 0):,} ratings)</p>
                            {f"<p><strong>📅 Year:</strong> {book.get('year')}</p>" if book.get('year') else ""}
                        </div>
                        """, unsafe_allow_html=True)
                        
                        # Expandable description if available
                        with st.expander("📖 More details"):
                            st.write(f"**Subjects:** {', '.join(book.get('subjects', [])[:5])}")
                
                # Download button
                if unique_recs:
                    csv_data = "Title,Author,Rating,Year\n"
                    for book in unique_recs[:num_recommendations]:
                        csv_data += f'"{book.get("title", "")}","{book.get("author", "")}",{book.get("avg_rating", 0)}, {book.get("year", "")}\n'
                    
                    st.download_button(
                        label="📥 Download Recommendations (CSV)",
                        data=csv_data,
                        file_name="book_recommendations.csv",
                        mime="text/csv"
                    )

# Footer
st.markdown("---")
st.caption("🎓 Powered by Open Library API | Built with Streamlit")