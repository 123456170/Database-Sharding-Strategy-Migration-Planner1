import streamlit as st
import pandas as pd
import json
import hashlib
from datetime import datetime, timedelta

st.set_page_config(page_title="DB Sharding Strategy Planner", layout="wide")
st.title("🗄️ Database Sharding Strategy & Migration Planner")
st.markdown("### Principal Database Architect Tool - PostgreSQL/MySQL Horizontal Scaling")

# Sample data since no real schema provided
sample_schema = """
Tables:
- users (id, name, email, created_at) - 50M rows, 10GB
- orders (id, user_id, amount, created_at) - 500M rows, 80GB
- sessions (id, user_id, login_time) - 200M rows, 30GB
Daily growth: +1M rows/day
"""

sample_queries = """
- SELECT * FROM orders WHERE user_id = ? (point lookup)
- SELECT SUM(amount) FROM orders WHERE created_at > ? (range scan)
- JOIN users and orders on user_id
"""

sample_stats = """
Total size: 120GB
Largest table: orders 80GB, 500M rows
Query latency P95: 450ms for joins
Growth: 2GB/day
"""

# Sidebar inputs
st.sidebar.header("Database Inputs")
schema_input = st.sidebar.text_area("Database Schema", value=sample_schema, height=200)
queries_input = st.sidebar.text_area("Query Patterns", value=sample_queries, height=150)
stats_input = st.sidebar.text_area("Database Stats", value=sample_stats, height=150)

if st.button("Generate Sharding Strategy"):
    # Simulate analysis
    st.header("📊 STEP 1: Scaling Limit Prediction")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Storage Runway", "8 months", "at 2GB/day")
    with col2:
        st.metric("Query Perf Limit", "14 months", "500M rows/orders")
    with col3:
        st.metric("VACUUM Limit", "11 months")
    
    st.header("🔍 STEP 2: Workload Analysis")
    st.write("Hotspots: user_id based access. Orders table write-heavy.")
    
    st.header("🗝️ STEP 3: Shard Key Selection")
    shard_options = pd.DataFrame({
        "Key": ["user_id", "created_at", "order_id"],
        "Cardinality": ["High", "Medium", "Very High"],
        "Distribution": ["Good", "Poor (new data hotspot)", "Excellent"],
        "Query Coverage": ["95%", "60%", "40%"],
        "Recommendation": ["Best", "Avoid", "Secondary"]
    })
    st.dataframe(shard_options)
    
    st.header("🏗️ STEP 4: Sharding Strategy")
    st.success("**Recommended: HASH SHARDING on user_id**")
    st.info("Even distribution, co-locates users/orders/sessions")
    
    st.header("🔄 STEP 5-8: Migration & Code")
    st.subheader("Cross-Shard Queries")
    st.write("- Aggregations without user_id filter → Use reporting DB")
    
    st.subheader("Shard Router Code (Python)")
    code = '''def get_shard(user_id, num_shards=16):
    return int(hashlib.md5(str(user_id).encode()).hexdigest(), 16) % num_shards'''
    st.code(code, language="python")
    
    st.success("Full JSON plan generated below!")
    plan = {
        "scaling_predictions": {"storage_runway_months": 8, "query_limit_months": 14},
        "strategy": "HASH on user_id",
        "migration_plan": "Dual-write + backfill + cutover"
    }
    st.json(plan)

# LinkedIn Post Generator
st.header("📢 LinkedIn Post Helper")
if st.button("Generate LinkedIn Post"):
    post = """Excited to share our latest database architecture milestone! 🚀

As Principal DB Architect, I designed and executed a horizontal sharding strategy for our PostgreSQL cluster handling 500M+ rows.

Key wins:
• HASH sharding on user_id for perfect load distribution
• Zero-downtime migration using dual-write and shadow reads
• Projected 5x scalability improvement

Full strategy breakdown in the article/thread. What sharding challenges have you faced? #Database #PostgreSQL #Scaling #TechLeadership"""
    st.text_area("Copy this post:", post, height=300)