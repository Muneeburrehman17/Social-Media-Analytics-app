import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import numpy as np
from datetime import datetime, timedelta
import random

# Page config
st.set_page_config(
    page_title="Social Media Analytics Pro Max",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 2rem;
    }
    
    .insight-card {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
    
    .prediction-card {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Generate sample data
@st.cache_data
def generate_sample_data():
    platforms = ['Instagram', 'Facebook', 'Twitter', 'LinkedIn', 'TikTok', 'YouTube']
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    
    platform_configs = {
        'Instagram': {'base_followers': 25000, 'eng_rate': 3.5, 'revenue_mult': 1.2},
        'Facebook': {'base_followers': 35000, 'eng_rate': 2.8, 'revenue_mult': 1.0},
        'Twitter': {'base_followers': 15000, 'eng_rate': 2.1, 'revenue_mult': 0.8},
        'LinkedIn': {'base_followers': 8000, 'eng_rate': 4.2, 'revenue_mult': 1.5},
        'TikTok': {'base_followers': 45000, 'eng_rate': 6.8, 'revenue_mult': 1.3},
        'YouTube': {'base_followers': 12000, 'eng_rate': 5.1, 'revenue_mult': 1.8}
    }
    
    data = []
    for platform in platforms:
        config = platform_configs[platform]
        base_followers = config['base_followers']
        
        for i, date in enumerate(dates):
            growth_factor = 1 + (i / len(dates)) * 0.3
            seasonal_factor = 1 + 0.1 * np.sin(2 * np.pi * i / 365)
            weekend_factor = 1.15 if date.weekday() >= 5 else 1.0
            
            followers = int(base_followers * growth_factor * seasonal_factor)
            engagement_rate = config['eng_rate'] * seasonal_factor * weekend_factor + random.uniform(-0.5, 0.5)
            
            posts = random.randint(1, 8) if date.weekday() < 5 else random.randint(2, 12)
            likes = int(followers * engagement_rate / 100 * random.uniform(0.8, 1.2))
            comments = int(likes * random.uniform(0.05, 0.15))
            shares = int(likes * random.uniform(0.02, 0.08))
            reach = int(followers * random.uniform(0.3, 0.8))
            impressions = int(reach * random.uniform(1.5, 3.0))
            
            data.append({
                'Date': date,
                'Platform': platform,
                'Followers': followers,
                'Engagement_Rate': round(max(0.5, engagement_rate), 2),
                'Posts': posts,
                'Likes': likes,
                'Comments': comments,
                'Shares': shares,
                'Reach': reach,
                'Impressions': impressions,
                'Click_Through_Rate': round(random.uniform(0.8, 4.5), 2),
                'Cost_Per_Click': round(random.uniform(0.15, 1.8), 2),
                'Revenue': round(likes * config['revenue_mult'] * random.uniform(0.1, 0.3), 2),
                'Video_Views': random.randint(500, 15000) if platform in ['TikTok', 'YouTube', 'Instagram'] else 0,
                'Profile_Visits': random.randint(50, 1000),
                'Website_Clicks': random.randint(10, 200)
            })
    
    return pd.DataFrame(data)

# AI insights
def generate_ai_insights(df):
    insights = []
    
    best_platform = df.groupby('Platform')['Engagement_Rate'].mean().idxmax()
    best_engagement = df.groupby('Platform')['Engagement_Rate'].mean().max()
    insights.append(f"🏆 **AI Insight**: {best_platform} shows highest engagement at {best_engagement:.2f}%")
    
    revenue_per_platform = df.groupby('Platform')['Revenue'].sum()
    top_revenue_platform = revenue_per_platform.idxmax()
    insights.append(f"💰 **Revenue Leader**: {top_revenue_platform} generates maximum revenue")
    
    total_engagement = df['Likes'].sum() + df['Comments'].sum() + df['Shares'].sum()
    insights.append(f"📊 **Total Engagement**: {total_engagement:,} interactions across all platforms")
    
    return insights

# Real-time metrics
@st.cache_data(ttl=300)
def get_realtime_metrics():
    return {
        'live_users': random.randint(150, 500),
        'active_campaigns': random.randint(5, 15),
        'conversion_rate': round(random.uniform(2.1, 4.8), 2),
        'server_status': 'Online' if random.random() > 0.1 else 'Maintenance'
    }

def main():
    st.markdown('<h1 class="main-header">🚀 Social Media Analytics Pro Max</h1>', unsafe_allow_html=True)
    
    # Real-time status
    realtime_data = get_realtime_metrics()
    status_col1, status_col2, status_col3, status_col4 = st.columns(4)
    
    with status_col1:
        st.metric("🔴 Live Users", realtime_data['live_users'])
    with status_col2:
        st.metric("📢 Active Campaigns", realtime_data['active_campaigns'])
    with status_col3:
        st.metric("💹 Conversion Rate", f"{realtime_data['conversion_rate']}%")
    with status_col4:
        status_color = "🟢" if realtime_data['server_status'] == 'Online' else "🟡"
        st.metric(f"{status_color} Status", realtime_data['server_status'])
    
    # Sidebar
    st.sidebar.title("🎛️ Advanced Controls")
    
    # Load data
    df = generate_sample_data()
    
    # Date range
    st.sidebar.subheader("📅 Date Range")
    date_preset = st.sidebar.selectbox(
        "Quick Select",
        options=['Last 30 Days', 'Last 90 Days', 'This Year', 'All Time']
    )
    
    if date_preset == 'Last 30 Days':
        end_date = df['Date'].max()
        start_date = end_date - timedelta(days=30)
    elif date_preset == 'Last 90 Days':
        end_date = df['Date'].max()
        start_date = end_date - timedelta(days=90)
    else:
        start_date = df['Date'].min()
        end_date = df['Date'].max()
    
    # Platform selector
    platforms = st.sidebar.multiselect(
        "🎯 Select Platforms",
        options=df['Platform'].unique(),
        default=df['Platform'].unique()
    )
    
    # Filter data
    filtered_df = df[
        (df['Date'] >= pd.to_datetime(start_date)) &
        (df['Date'] <= pd.to_datetime(end_date)) &
        (df['Platform'].isin(platforms))
    ]
    
    # Generate insights
    ai_insights = generate_ai_insights(filtered_df)
    
    # KPI Dashboard
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        total_followers = filtered_df['Followers'].sum()
        st.metric("Total Followers", f"{total_followers:,}", delta="12.5%")
    
    with col2:
        avg_engagement = filtered_df['Engagement_Rate'].mean()
        st.metric("Avg Engagement", f"{avg_engagement:.2f}%", delta="3.2%")
    
    with col3:
        total_reach = filtered_df['Reach'].sum()
        st.metric("Total Reach", f"{total_reach:,}", delta="8.7%")
    
    with col4:
        total_revenue = filtered_df['Revenue'].sum()
        st.metric("Revenue", f"${total_revenue:,.0f}", delta="15.3%")
    
    with col5:
        avg_ctr = filtered_df['Click_Through_Rate'].mean()
        st.metric("Avg CTR", f"{avg_ctr:.2f}%", delta="1.8%")
    
    # AI Insights
    st.markdown("### 🤖 AI-Powered Insights")
    insight_cols = st.columns(len(ai_insights))
    for i, insight in enumerate(ai_insights):
        with insight_cols[i]:
            st.markdown(f'<div class="insight-card">{insight}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Charts
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📈 Overview", "🎯 Engagement", "💰 Revenue", "📊 Comparison", "🔮 Predictions"])
    
    with tab1:
        col1, col2 = st.columns(2)
        
        with col1:
            daily_followers = filtered_df.groupby(['Date', 'Platform'])['Followers'].sum().reset_index()
            fig1 = px.line(daily_followers, x='Date', y='Followers', color='Platform',
                          title="📈 Followers Growth Over Time")
            fig1.update_layout(height=400)
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            platform_engagement = filtered_df.groupby('Platform')['Engagement_Rate'].mean().reset_index()
            fig2 = px.bar(platform_engagement, x='Platform', y='Engagement_Rate',
                         title="🎯 Average Engagement Rate by Platform",
                         color='Engagement_Rate', color_continuous_scale='viridis')
            fig2.update_layout(height=400)
            st.plotly_chart(fig2, use_container_width=True)
    
    with tab2:
        col1, col2 = st.columns(2)
        
        with col1:
            engagement_metrics = filtered_df.groupby('Platform')[['Likes', 'Comments', 'Shares']].sum().reset_index()
            fig3 = px.bar(engagement_metrics, x='Platform', y=['Likes', 'Comments', 'Shares'],
                         title="💬 Engagement Metrics by Platform", barmode='group')
            fig3.update_layout(height=400)
            st.plotly_chart(fig3, use_container_width=True)
        
        with col2:
            fig4 = px.violin(filtered_df, x='Platform', y='Engagement_Rate',
                           title="📊 Engagement Rate Distribution", box=True)
            fig4.update_layout(height=400)
            st.plotly_chart(fig4, use_container_width=True)
    
    with tab3:
        col1, col2 = st.columns(2)
        
        with col1:
            revenue_by_platform = filtered_df.groupby('Platform')['Revenue'].sum().reset_index()
            fig5 = px.pie(revenue_by_platform, values='Revenue', names='Platform',
                         title="💰 Revenue Distribution by Platform")
            fig5.update_layout(height=400)
            st.plotly_chart(fig5, use_container_width=True)
        
        with col2:
            roi_data = filtered_df.groupby('Platform').agg({
                'Revenue': 'sum',
                'Cost_Per_Click': 'mean',
                'Click_Through_Rate': 'mean'
            }).reset_index()
            
            fig6 = px.scatter(roi_data, x='Cost_Per_Click', y='Revenue', 
                             size='Click_Through_Rate', color='Platform',
                             title="📊 ROI Analysis: Cost vs Revenue")
            fig6.update_layout(height=400)
            st.plotly_chart(fig6, use_container_width=True)
    
    with tab4:
        # Platform comparison radar chart
        platform_metrics = filtered_df.groupby('Platform').agg({
            'Followers': 'mean',
            'Engagement_Rate': 'mean',
            'Reach': 'mean',
            'Click_Through_Rate': 'mean'
        }).reset_index()
        
        # Normalize data
        for col in ['Followers', 'Engagement_Rate', 'Reach', 'Click_Through_Rate']:
            platform_metrics[f'{col}_norm'] = (platform_metrics[col] - platform_metrics[col].min()) / (platform_metrics[col].max() - platform_metrics[col].min()) * 100
        
        fig7 = go.Figure()
        
        for platform in platform_metrics['Platform']:
            platform_data = platform_metrics[platform_metrics['Platform'] == platform]
            fig7.add_trace(go.Scatterpolar(
                r=[platform_data['Followers_norm'].iloc[0], 
                   platform_data['Engagement_Rate_norm'].iloc[0],
                   platform_data['Reach_norm'].iloc[0], 
                   platform_data['Click_Through_Rate_norm'].iloc[0]],
                theta=['Followers', 'Engagement', 'Reach', 'CTR'],
                fill='toself',
                name=platform
            ))
        
        fig7.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=True,
            title="🎯 Platform Performance Comparison",
            height=500
        )
        st.plotly_chart(fig7, use_container_width=True)
    
    with tab5:
        st.subheader("🔮 Predictive Analytics")
        
        # Simple predictions
        predictions = {}
        for platform in platforms:
            platform_data = filtered_df[filtered_df['Platform'] == platform]
            if len(platform_data) > 0:
                current_followers = platform_data['Followers'].iloc[-1]
                growth_rate = random.uniform(5, 25)
                predicted_followers = int(current_followers * (1 + growth_rate/100))
                predictions[platform] = {
                    'current': current_followers,
                    'predicted': predicted_followers,
                    'growth': growth_rate
                }
        
        pred_col1, pred_col2 = st.columns(2)
        
        with pred_col1:
            st.markdown("### 📈 30-Day Follower Predictions")
            for platform, pred in predictions.items():
                growth_color = "🟢" if pred['growth'] > 10 else "🟡"
                st.markdown(f'<div class="prediction-card">{growth_color} **{platform}**: {pred["predicted"]:,} followers (+{pred["growth"]:.1f}%)</div>', unsafe_allow_html=True)
        
        with pred_col2:
            if predictions:
                pred_df = pd.DataFrame([
                    {'Platform': platform, 'Predicted_Followers': pred['predicted'], 'Growth_Rate': pred['growth']}
                    for platform, pred in predictions.items()
                ])
                
                fig_pred = px.bar(pred_df, x='Platform', y='Predicted_Followers',
                                color='Growth_Rate', color_continuous_scale='Viridis',
                                title="📊 30-Day Growth Predictions")
                fig_pred.update_layout(height=400)
                st.plotly_chart(fig_pred, use_container_width=True)
    
    # Data Explorer
    st.markdown("---")
    st.subheader("📋 Data Explorer")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        sort_by = st.selectbox("Sort by", options=['Date', 'Platform', 'Followers', 'Engagement_Rate', 'Revenue'])
    
    with col2:
        sort_order = st.selectbox("Order", options=['Descending', 'Ascending'])
    
    with col3:
        show_rows = st.selectbox("Show rows", options=[10, 25, 50, 100])
    
    # Display data
    ascending = True if sort_order == 'Ascending' else False
    sorted_df = filtered_df.sort_values(by=sort_by, ascending=ascending).head(show_rows)
    
    st.dataframe(sorted_df, use_container_width=True)
    
    # Download
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="📥 Download Data as CSV",
        data=csv,
        file_name=f"social_media_analytics_{datetime.now().strftime('%Y%m%d')}.csv",
        mime="text/csv"
    )
    
    # Summary
    st.markdown("---")
    st.markdown("### 📊 Performance Summary")
    
    summary_col1, summary_col2, summary_col3 = st.columns(3)
    
    with summary_col1:
        st.metric("Total Data Points", f"{len(filtered_df):,}")
        st.metric("Platforms Analyzed", len(filtered_df['Platform'].unique()))
    
    with summary_col2:
        st.metric("Date Range", f"{(filtered_df['Date'].max() - filtered_df['Date'].min()).days} days")
        st.metric("Avg Daily Posts", f"{filtered_df['Posts'].mean():.1f}")
    
    with summary_col3:
        total_engagement = filtered_df['Likes'].sum() + filtered_df['Comments'].sum() + filtered_df['Shares'].sum()
        st.metric("Total Engagement", f"{total_engagement:,}")
        roi = (filtered_df['Revenue'].sum() / (filtered_df['Cost_Per_Click'].sum() + 1)) * 100
        st.metric("ROI", f"{roi:.1f}%")

# Footer
def show_footer():
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 20px;'>
        <p>🚀 <strong>Social Media Analytics Pro Max</strong> | Powered by AI & Advanced Analytics</p>
        <p>📊 Real-time insights • 🤖 AI predictions • 📈 Advanced visualizations</p>
        <p><small>© 2024 Analytics Pro. Built with Streamlit & ❤️</small></p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
    show_footer()