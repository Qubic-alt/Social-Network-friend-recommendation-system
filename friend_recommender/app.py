import streamlit as st
from recommender import FriendRecommender

# -------------------------------
# Streamlit UI Configuration
# -------------------------------
st.set_page_config(
    page_title="Friend Recommendation System",
    page_icon="🤝",
    layout="centered"
)

# Title Section
st.markdown("""
    <h1 style='text-align: center; color:#4B9CD3;'>🤝 Friend Recommendation System</h1>
    <p style='text-align: center; font-size:18px;'>
        Smart suggestions based on your social graph using NetworkX.
    </p>
""", unsafe_allow_html=True)


# Load recommender
@st.cache_resource
def load_recommender():
    return FriendRecommender()

recommender = load_recommender()

st.info(f"📌 Graph Loaded: {recommender.graph.number_of_nodes()} users, {recommender.graph.number_of_edges()} connections")


# -------------------------------
# Recommendation Controls
# -------------------------------
st.subheader("🔎 Generate Recommendations")

user_ids = sorted(list(recommender.graph.nodes()))
selected_user = st.selectbox("Select User ID", user_ids)

method = st.radio(
    "Choose Recommendation Method",
    [
        "common (Common Neighbors)",
        "jaccard (Jaccard Coefficient)",
        "adamic (Adamic-Adar Index)",
        "popular (Most Popular Users)",
    ]
)

top_k = st.slider("Number of Recommendations", 1, 20, 5)



if st.button("🚀 Generate Recommendations"):
    method_key = method.split(" ")[0]  
    recs = recommender.display_recommendations(selected_user, method=method_key, top_k=top_k)

    st.success(f"Recommendations for **User {selected_user}** using **{method}**")

  
    results = []
    for rec_id, score in recs:
        name = recommender.graph.nodes[rec_id]["name"]
        age = recommender.graph.nodes[rec_id].get("age", "-")
        loc = recommender.graph.nodes[rec_id].get("location", "")
        results.append({"User ID": rec_id, "Name": name, "Age": age, "Location": loc, "Score": round(score, 4)})

    st.table(results)

    if not recs:
        st.warning("No recommendations found for this user.")


# -------------------------------
# Footer
# -------------------------------
st.markdown("""
    <hr>
    <p style='text-align:center'>
       Built with ❤️ 2025
    </p>
""", unsafe_allow_html=True
)