import streamlit as st
import pickle
import numpy as np

# Page configuration (Website ka title aur layout set karne ke liye)
st.set_page_config(page_title="Book Recommender System", layout="wide")

# 1. Files ko load karna
popular_df = pickle.load(open('popular.pkl', 'rb'))
pt = pickle.load(open('pt.pkl', 'rb'))
similarity_scores = pickle.load(open('similarity.pkl', 'rb'))

# Title of the App
st.title("📚 Book Recommender System")
st.write("Find your next favorite book based on what you love!")

# --- SECTION 1: TOP 50 POPULAR BOOKS ---
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Home (Popular Books)", "Recommend Books"])

if page == "Home (Popular Books)":
    st.header("🔥 Top 50 Popular Books")

    # 4 columns ki grid banana books display karne ke liye
    cols = st.columns(4)

    # loop chala kar saari popular books ko card format mein dikhana
    for index, row in popular_df.iterrows():
        col_idx = index % 4  # Decide karega ki konsi column mein jayega
        with cols[col_idx]:
            st.image(row['Image-URL-M'], use_container_width=True)
            st.subheader(row['Book-Title'])
            st.text(f"Author: {row['Book-Author']}")
            st.text(f"Avg Rating: {round(row['avg_rating'], 2)}")
            st.markdown("---")

# --- SECTION 2: RECOMMENDATION SYSTEM ---
elif page == "Recommend Books":
    st.header("🎯 Get Book Recommendations")

    # Dropdown mein dikhane ke liye saari books ke titles list format mein
    book_list = list(pt.index)

    selected_book = st.selectbox(
        "Type or select a book you like:",
        book_list
    )

    if st.button("Recommend"):
        # 1. Selected book ka index nikalna
        index = np.where(pt.index == selected_book)[0][0]

        # 2. Similarity scores nikal kar unhe sort karna (top 5 nikalne ke liye)
        similar_items = sorted(list(enumerate(similarity_scores[index])), key=lambda x: x[1], reverse=True)[1:6]

        st.success(f"Books similar to '{selected_book}':")

        # 5 books ko horizontally dikhane ke liye 5 columns
        rec_cols = st.columns(5)

        for i, item in enumerate(similar_items):
            book_title = pt.index[item[0]]

            # Original dataset (popular_df ya clean data) se baki details (Image, Author) fetch karna
            # Note: Maan kar chal rahe hain ki popular_df ya kisi dataframe mein 'Book-Title' unique list hai.
            # Agar kisi book ki image nahi milti toh fallback ke liye filter lagaya hai.
            book_data = popular_df[popular_df['Book-Title'] == book_title].drop_duplicates('Book-Title')

            with rec_cols[i]:
                if not book_data.empty:
                    st.image(book_data['Image-URL-M'].values[0], use_container_width=True)
                    st.write(f"**{book_title}**")
                    st.text(f"by {book_data['Book-Author'].values[0]}")
                else:
                    st.write(f"**{book_title}**")