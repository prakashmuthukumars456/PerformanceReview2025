import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="2025 Performance Review - Prakash M",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
    }
    .big-font {
        font-size: 24px !important;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

# SINGLE PAGE PERFORMANCE REVIEW
st.title("🎯 2025 Performance Review")
st.markdown("### Prakash M | Senior Software Engineer | 7 Years Experience")
st.markdown("---")

# Key metrics in columns
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="Total Features",
        value="6",
        delta="5 Major + General Stories"
    )

with col2:
    st.metric(
        label="Total Story Points",
        value="247",
        delta="Done: 139 | DVM: 18 | Spike: 90"
    )

with col3:
    st.metric(
        label="Technical Proposals",
        value="11",
        delta="Architecture & Process"
    )

with col4:
    st.metric(
        label="KT Sessions Led",
        value="4+",
        delta="Team Enablement"
    )

st.markdown("---")

# Work Items Breakdown
st.subheader("📊 ADO Work Items Summary (Total: 247 Story Points)")

work_items_data = pd.DataFrame({
    'Category': ['Done', 'DVM & Findings Review', 'Stories from Spike'],
    'Story Points': [139, 18, 90],
    'Status': ['Completed', 'Approved', 'Implemented']
})

col1, col2 = st.columns([2, 1])

with col1:
    fig = px.bar(work_items_data, x='Category', y='Story Points',
                color='Story Points',
                color_continuous_scale='Viridis',
                text='Story Points',
                title="Story Points Distribution by Status")
    fig.update_traces(textposition='outside')
    fig.update_layout(showlegend=False, height=300)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.markdown("<br>", unsafe_allow_html=True)
    st.dataframe(work_items_data[['Category', 'Story Points']], hide_index=True, use_container_width=True, height=143)

st.markdown("---")

# Features Delivered
st.subheader("🚀 Major Features Delivered (2025)")

features_list = [
    {"name": "General Story Points", "quarter": "Q1-Q4", "points": "139 pts", "icon": "📦"},
    {"name": "Enhanced Condition - FulfillmentSaga", "quarter": "Q4", "points": "NA pts", "icon": "⚡"},
    {"name": "Dynamic App Config - Sentinel Key Mgmt & Feature Flags [Spike 350923]", "quarter": "Q2", "points": "30 pts", "icon": "🔐"},
    {"name": "SemaphoreSlim-Based Runtime Improvement [Spike 378676]", "quarter": "Q3", "points": "7 pts", "icon": "⚙️"},
    {"name": "Azure Resource Alerts & Inventory [Spike 400832]", "quarter": "Q4", "points": "10 pts", "icon": "📊"},
    {"name": "Data Ingestion for Partner/Prospect [Spike 349969 & 349963]", "quarter": "Q3", "points": "43 pts", "icon": "🔧"}
]

cols = st.columns(3)
for idx, feature in enumerate(features_list):
    with cols[idx % 3]:
        st.markdown(f"""
        <div style='background-color: #f0f2f6; padding: 15px; border-radius: 8px; margin-bottom: 10px;'>
            <div style='font-size: 24px;'>{feature['icon']}</div>
            <div style='font-weight: bold; margin-top: 5px; font-size: 14px;'>{feature['name']}</div>
            <div style='color: #666; font-size: 13px;'>{feature['quarter']} • {feature['points']}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# Technical Leadership
st.subheader("💡 Technical Proposals & Innovations (11 Key Proposals)")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Architecture & Design:**
    
    1. Builder Pattern document - Avoid constructor explosion for NafX Events
    2. New PR Template introduced for better code reviews
    3. Azure Inventory for Prospect Service SRE Alerts
    4. Utility Tool runtime improvement (VM cost & runtime optimization)
    5. Unblocked major Saga implementation blockers
    6. AssemblyLoadContext in NetCore optimization
    """)

with col2:
    st.markdown("""
    **Technical Solutions:**
    
    7. New Relic with .NET6 support inconsistencies resolution
    8. .NET8 migration: Azure config & isolated worker process
    9. Obfuscation of NR logs for security compliance
    10. SentinelKey auto-updates via deployment + FF status endpoint
    11. TestNboController for E-Sign PROD testing + extensible design
    """)

st.markdown("---")

# Team Impact
st.subheader("🎯 Team Enablement & Process Improvements")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **Knowledge Transfer Sessions:**
    
    - **TLS/SSL protocols & algorithms** - Deep-dive technical session
    - **Docker fundamentals training** - Container technology introduction
    - **SRE KT for Prospect Service** - Supporting operations team
    - **Mentoring juniors** - Best practices and coding standards
    
    **Process Improvements:**
    
    - Optimized Agile ceremonies timing (overlap hours post-retro)
    - Improved Refinement/Sprint Planning/Retro scheduling
    - Enhanced team collaboration across time zones
    """)

with col2:
    st.markdown("""
    **Key Accomplishments:**
    
    - ✅ **Gained onshore confidence** - PROD access & ownership
    - ✅ **Can Led release management** - Shadowed End-to-end responsibility
    - ✅ **Research & implementation** - Always first to pick new tech
    - ✅ **Created onboarding documentation** - Comprehensive guide
    - ✅ **Complex implementations** - Consistently tackle challenging work
    - ✅ **Cross-team collaboration** - BV, Condition services, EPS, Deals, NH/NL
    """)

st.markdown("---")

# Impact Summary
st.subheader("📈 2025 Impact Summary")

impact_cols = st.columns(4)

with impact_cols[0]:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background-color: #e8f4f8; border-radius: 10px;'>
        <div style='font-size: 36px; font-weight: bold; color: #0066cc;'>247</div>
        <div style='color: #666; font-size: 14px;'>Story Points Delivered</div>
    </div>
    """, unsafe_allow_html=True)

with impact_cols[1]:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background-color: #e8f8e8; border-radius: 10px;'>
        <div style='font-size: 36px; font-weight: bold; color: #00aa00;'>11</div>
        <div style='color: #666; font-size: 14px;'>Technical Proposals</div>
    </div>
    """, unsafe_allow_html=True)

with impact_cols[2]:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background-color: #f8f0e8; border-radius: 10px;'>
        <div style='font-size: 36px; font-weight: bold; color: #cc6600;'>6</div>
        <div style='color: #666; font-size: 14px;'>Major Features</div>
    </div>
    """, unsafe_allow_html=True)

with impact_cols[3]:
    st.markdown("""
    <div style='text-align: center; padding: 20px; background-color: #f0e8f8; border-radius: 10px;'>
        <div style='font-size: 36px; font-weight: bold; color: #6600cc;'>4+</div>
        <div style='color: #666; font-size: 14px;'>KT Sessions Led</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Quarter-wise breakdown
st.subheader("📅 Quarterly Performance Breakdown")

quarterly_features = pd.DataFrame({
    'Quarter': ['Q2', 'Q3', 'Q3', 'Q4', 'Q4', 'Q1-Q4'],
    'Feature': [
        'Sentinel Key Management',
        'SemaphoreSlim Runtime',
        'Data Ingestion',
        'FulfillmentSaga',
        'Azure Alerts',
        'General Stories'
    ],
    'Points': [30, 7, 43, 0, 10, 139]
})

fig = px.bar(quarterly_features, x='Quarter', y='Points', 
            color='Feature',
            text='Points',
            title="Story Points Distribution by Quarter",
            height=350)
fig.update_traces(textposition='outside')
st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p style='font-size: 14px;'><strong>2025 Performance Review Dashboard | Prakash M | Senior Software Engineer</strong></p>
        <p style='font-size: 12px;'>Ready for discussion - Scheduled a 1:1 for detailed review on 22/12/2025</p>
    </div>
""", unsafe_allow_html=True)
