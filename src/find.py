def identify_data_roles(df):
    keywords = ["data", "analyst", "engineer", "bi", "machine learning"]
    
    df["is_data_role"] = df["job_title"].astype(str).str.lower().apply(
        lambda x: any(k in x for k in keywords)
    )
    
    return df