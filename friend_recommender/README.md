# Social Network Friend Recommendation System

This is a simple, local Python project that:
- Generates a synthetic social network with 100 users.
- Builds a graph with `networkx`.
- Recommends friends using graph-based algorithms:
  - Common Neighbors
  - Jaccard Coefficient
  - Adamic-Adar Index
  - Most Popular (baseline)

## Run
1. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Generate data (creates `data/users.csv` and `data/edges.csv`):
   ```
   python generate_data.py
   ```
3. Run the recommender:
   ```
   python main.py
   ```

## Files
- `generate_data.py` — creates the synthetic dataset (100 users).
- `recommender.py` — core recommender implementation.
- `main.py` — CLI to run recommendations.
- `data/` — contains generated `users.csv` and `edges.csv`.
