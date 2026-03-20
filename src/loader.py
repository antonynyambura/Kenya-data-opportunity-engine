import pandas as pd
import os

# Get project root (go up from src/)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_jobs():
    path = os.path.join(BASE_DIR, "data", "raw", "jobs.csv")
    return pd.read_csv(path)

def load_registrations():
    path = os.path.join(BASE_DIR, "data", "raw", "registrations.csv")
    return pd.read_csv(path)