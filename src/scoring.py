def score_companies(df):
    counts = df["company"].value_counts().reset_index()
    counts.columns = ["company", "hiring_count"]
    
    counts["score"] = counts["hiring_count"] * 2
    
    return counts.sort_values(by="score", ascending=False)