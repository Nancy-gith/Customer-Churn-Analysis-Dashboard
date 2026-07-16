import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# Set page configuration to make it look professional and wide
st.set_page_config(
    page_title="Customer Churn Analysis - Executive Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom High-End SaaS Dark Theme Stylesheet for Premium Layout
st.markdown("""
<style>
    /* General Theme Controls */
    .stApp {
        background-color: #0E1117;
        color: #E2E8F0;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Hide default Streamlit decorator */
    header {visibility: hidden;}
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    
    /* Scrollbar Design */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    ::-webkit-scrollbar-track {
        background: #0E1117;
    }
    ::-webkit-scrollbar-thumb {
        background: #1F2937;
        border-radius: 4px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: #4F8BF9;
    }
    
    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #161D26 !important;
        border-right: 1px solid #233041 !important;
    }
    
    /* Sidebar Brand Card */
    .brand-box {
        background: linear-gradient(135deg, #1E293B, #0F172A);
        border: 1px solid #2D3748;
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 20px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .brand-title {
        color: #FFFFFF !important;
        font-size: 1.25rem !important;
        font-weight: 800 !important;
        margin: 0 !important;
        letter-spacing: 0.05em;
    }
    .brand-subtitle {
        color: #00C2A8 !important;
        font-size: 0.8rem !important;
        margin: 2px 0 0 0 !important;
        text-transform: uppercase;
        font-weight: 600;
    }
    
    /* Sidebar Description & Labels */
    .sidebar-desc {
        color: #9CA3AF;
        font-size: 0.85rem;
        margin-bottom: 12px;
        line-height: 1.45;
    }
    .sidebar-divider {
        border-top: 1px solid #233041;
        margin: 15px 0;
    }
    
    /* Executive Section Title Headers */
    .section-header {
        font-size: 1.55rem;
        font-weight: 700;
        color: #00C2A8;
        border-bottom: 2px solid #233041;
        padding-bottom: 6px;
        margin-top: 40px;
        margin-bottom: 22px;
    }
    
    /* KPI Card styling with individual top border colorings */
    .kpi-card {
        background-color: #1A1F2C;
        border: 1px solid #2D3748;
        border-radius: 12px;
        padding: 18px 20px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.12);
        display: flex;
        align-items: center;
        height: 105px;
        transition: transform 0.2s cubic-bezier(0.4, 0, 0.2, 1), box-shadow 0.2s ease;
        margin-bottom: 15px;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 18px rgba(0, 0, 0, 0.22);
    }
    .kpi-card.kpi-cust { border-top: 4px solid #4F8BF9; }
    .kpi-card.kpi-churn { border-top: 4px solid #EA4335; }
    .kpi-card.kpi-charges { border-top: 4px solid #F4B400; }
    .kpi-card.kpi-tenure { border-top: 4px solid #00C2A8; }
    
    .kpi-icon {
        font-size: 2.1rem;
        margin-right: 18px;
        display: flex;
        align-items: center;
        justify-content: center;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 8px;
        width: 52px;
        height: 52px;
    }
    .kpi-data {
        flex-grow: 1;
    }
    .kpi-title {
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #A0AEC0;
        margin-bottom: 2px;
        font-weight: 600;
    }
    .kpi-value {
        font-size: 1.7rem;
        font-weight: 800;
        color: #FFFFFF;
        line-height: 1.1;
    }
    
    /* Styled Visualization card wrapper container */
    .viz-card {
        background-color: #1A1F2C;
        border: 1px solid #233041;
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 25px;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.15);
        transition: border-color 0.2s ease;
    }
    .viz-card:hover {
        border-color: #4F8BF9;
    }
    
    /* Active Filters Indicator card */
    .filter-badge-card {
        background-color: #161D26;
        border: 1px solid #233041;
        border-radius: 10px;
        padding: 14px 20px;
        margin-bottom: 25px;
        font-size: 0.9rem;
    }
    
    /* Highlighted Business Insights Box */
    .info-box {
        background-color: #161D26;
        border-left: 4px solid #00C2A8;
        border-radius: 0 8px 8px 0;
        padding: 14px 16px;
        margin-top: 15px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.08);
    }
    .info-title {
        font-weight: 700;
        color: #FFFFFF;
        font-size: 0.95rem;
        margin-bottom: 4px;
    }
    .info-text {
        font-size: 0.88rem;
        color: #AEB9E1;
        line-height: 1.45;
        margin: 0;
    }
    
    /* Footer Styling */
    .footer-container {
        text-align: center;
        padding: 35px 0 15px 0;
        margin-top: 50px;
        border-top: 1px solid #233041;
        font-size: 0.85rem;
        color: #718096;
        line-height: 1.6;
    }
    .footer-title {
        font-weight: 600;
        color: #A0AEC0;
        letter-spacing: 0.03em;
    }
    .footer-author {
        color: #4F8BF9;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Define the relative path to the Excel file
DATA_PATH = os.path.join("data", "Telco_customer_churn.xlsx")

# ==========================================
# matplotlib & Seaborn Theme Configuration
# ==========================================
def configure_plot_theme():
    """Sets a clean, transparent, sleek dark theme for Matplotlib/Seaborn plots."""
    plt.style.use('dark_background')
    plt.rcParams.update({
        'font.size': 9,
        'axes.labelsize': 10,
        'axes.titlesize': 11,
        'xtick.labelsize': 8.5,
        'ytick.labelsize': 8.5,
        'figure.facecolor': '#1A1F2C', # Blend with card backgrounds (was #0E1117)
        'axes.facecolor': '#161D26',   # Contrast chart drawing area
        'grid.color': '#233041',       # Soft dark gridlines
        'text.color': '#AEB9E1',
        'axes.labelcolor': '#AEB9E1',
        'xtick.color': '#8A99AD',
        'ytick.color': '#8A99AD',
        'axes.edgecolor': '#233041',
        'grid.linewidth': 0.5,
        'legend.facecolor': '#161D26',
        'legend.edgecolor': 'none',
        'legend.fontsize': 8.5
    })

# Configure plot parameters globally
configure_plot_theme()

# Premium diverging palette mapping
COLOR_LEVER = {'No': '#4F8BF9', 'Yes': '#EA4335'}

# ==========================================
# Unchanged Core Data Logic
# ==========================================
@st.cache_data
def load_data(file_path):
    """Loads the customer dataset from Excel with robust error handling."""
    if not os.path.exists(file_path):
        st.error(f"Data file not found at: {file_path}. Please check the directory structure.")
        return None
    try:
        return pd.read_excel(file_path)
    except Exception as e:
        st.error(f"Error loading Excel file: {e}")
        st.info("Please ensure that 'openpyxl' is installed and your Excel file is not corrupted.")
        return None

def clean_data(df):
    """Cleans raw dataframe: duplicates removal, types correction, missing-value handles."""
    df_clean = df.copy()
    df_clean = df_clean.drop_duplicates()
    df_clean['Total Charges'] = pd.to_numeric(df_clean['Total Charges'], errors='coerce')
    df_clean['Total Charges'] = df_clean['Total Charges'].fillna(0.0)
    
    if 'Churn Reason' in df_clean.columns:
        df_clean['Churn Reason'] = df_clean['Churn Reason'].fillna("Active Customer (No Churn)")
        
    return df_clean

def feature_engineering(df):
    """Generates Tenure Band and Monthly Charges Band features."""
    df_feat = df.copy()
    
    # 1. Tenure Band Bins
    tenure_bins = [-1, 12, 24, 48, float('inf')]
    tenure_labels = ["0–12 Months", "13–24 Months", "25–48 Months", "49+ Months"]
    df_feat['Tenure Band'] = pd.cut(
        df_feat['Tenure Months'], 
        bins=tenure_bins, 
        labels=tenure_labels
    )
    
    # 2. Monthly Charges Bins (balanced tertiles)
    df_feat['Monthly Charges Band'] = pd.qcut(
        df_feat['Monthly Charges'], 
        q=3, 
        labels=["Low", "Medium", "High"]
    )
    
    return df_feat

def calculate_kpis(df):
    """Calculates customer status indicators."""
    total_customers = len(df)
    if total_customers == 0:
        return 0, 0.0, 0.0, 0.0
    
    churn_rate = (df['Churn Value'].mean()) * 100
    avg_monthly_charges = df['Monthly Charges'].mean()
    avg_tenure = df['Tenure Months'].mean()
    
    return total_customers, churn_rate, avg_monthly_charges, avg_tenure

# ==========================================
# Sleek Chart Plotting Functions
# ==========================================



def plot_correlation_heatmap(df):
    """Correlation matrix for numerical features."""
    fig, ax = plt.subplots(figsize=(6, 4))
    cols = ['Tenure Months', 'Monthly Charges', 'Total Charges', 'Churn Value']
    cols_exist = [c for c in cols if c in df.columns]
    
    corr = df[cols_exist].corr()
    cmap = sns.diverging_palette(240, 10, as_cmap=True)
    
    sns.heatmap(
        corr, 
        annot=True, 
        cmap=cmap, 
        vmin=-1, 
        vmax=1, 
        fmt=".2f", 
        linewidths=0.5, 
        ax=ax,
        cbar_kws={'shrink': 0.70}
    )
    ax.set_title("Numerical Feature Interactions\nCorrelation coefficients of numeric characteristics", fontsize=11, fontweight='bold', pad=15, color='#FFFFFF')
    plt.tight_layout()
    return fig

def plot_categorical_churn(df, column_name, title_suffix, xlabel, rotate_x=False):
    """Categorical chart with consistent styling, title, and subtitles."""
    fig, ax = plt.subplots(figsize=(6, 3.8))
    
    # Specify observed=False for categorials to suppress pandas deprecation warning
    grouped = df.groupby([column_name, 'Churn Label'], observed=False).size().unstack(fill_value=0)
    for col in ['No', 'Yes']:
        if col not in grouped.columns:
            grouped[col] = 0
    grouped = grouped[['No', 'Yes']]
    
    # Chronological sort for Tenure Band
    if column_name == 'Tenure Band':
        order_list = ["0–12 Months", "13–24 Months", "25–48 Months", "49+ Months"]
        present_order = [o for o in order_list if o in grouped.index]
        if len(present_order) > 0:
            grouped = grouped.reindex(present_order)
            
    grouped.plot(kind='bar', stacked=False, color=['#4F8BF9', '#EA4335'], ax=ax, width=0.55, edgecolor='none')
    
    ax.set_title(f"Retention Profile by {title_suffix}\nCount of active vs. churned subscribers per segment", fontsize=11, fontweight='bold', pad=12, color='#FFFFFF')
    ax.set_xlabel(xlabel, fontsize=9.5)
    ax.set_ylabel("Customer Count", fontsize=9.5)
    ax.legend(["Retained (No)", "Churned (Yes)"], frameon=True, facecolor='#161D26', edgecolor='none')
    
    if rotate_x:
        plt.xticks(rotation=15, ha='right')
    else:
        plt.xticks(rotation=0)
        
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
        
    plt.tight_layout()
    return fig

def plot_monthly_charges_boxplot(df):
    """Monthly charges boxplot comparison."""
    fig, ax = plt.subplots(figsize=(6, 3.8))
    sns.boxplot(
        data=df, 
        x='Churn Label', 
        y='Monthly Charges', 
        hue='Churn Label',
        palette={'No': '#4F8BF9', 'Yes': '#EA4335'},
        legend=False,
        ax=ax,
        width=0.45
    )
    ax.set_title("Distribution of Monthly Charges\nMonthly bill increments comparing retained vs. churned cohorts", fontsize=11, fontweight='bold', pad=12, color='#FFFFFF')
    ax.set_xlabel("Churn Status", fontsize=9.5)
    ax.set_ylabel("Monthly Charges ($)", fontsize=9.5)
    
    # Establish numeric ticks prior to modifying text labels to satisfy layout checkers
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Retained (No)", "Churned (Yes)"])
    
    for spine in ['top', 'right']:
        ax.spines[spine].set_visible(False)
    plt.tight_layout()
    return fig




# ==========================================
# Brand Header & Sidebar Filter Controls
# ==========================================

st.sidebar.markdown("""
<div class="brand-box">
    <div class="brand-title" style="font-size: 1.1rem !important; line-height: 1.3;">Customer Churn Analysis Dashboard</div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
<div class="sidebar-desc">
    Interactive dashboard for analyzing customer churn patterns, identifying at-risk customers, and generating actionable business insights using the Telco Customer Churn dataset.
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("<div class=\"sidebar-divider\"></div>", unsafe_allow_html=True)
st.sidebar.markdown("<h4 style='font-size:0.95rem; font-weight:700; color:#00C2A8; margin-top:0;'>COHORT FILTERS</h4>", unsafe_allow_html=True)

# Load Spreadsheet
df_raw = load_data(DATA_PATH)

if df_raw is not None:
    # Clean & process dataset
    df_cleaned = clean_data(df_raw)
    df_processed = feature_engineering(df_cleaned)
    
    # Subscription Configuration Filters
    st.sidebar.markdown("<p style='font-size:0.8rem; font-weight:700; color:#718096; margin-bottom:5px; text-transform:uppercase;'>Subscription Parameters</p>", unsafe_allow_html=True)
    contracts = sorted(df_processed['Contract'].unique().tolist())
    selected_contracts = st.sidebar.multiselect("Contract Type", options=contracts, default=contracts)
    
    internet = sorted(df_processed['Internet Service'].unique().tolist())
    selected_internet = st.sidebar.multiselect("Internet Service Type", options=internet, default=internet)
    
    st.sidebar.markdown("<div class=\"sidebar-divider\"></div>", unsafe_allow_html=True)
    
    # Billing Configuration Filters
    st.sidebar.markdown("<p style='font-size:0.8rem; font-weight:700; color:#718096; margin-bottom:5px; text-transform:uppercase;'>Billing Details</p>", unsafe_allow_html=True)
    payments = sorted(df_processed['Payment Method'].unique().tolist())
    selected_payments = st.sidebar.multiselect("Payment Method", options=payments, default=payments)
    
    tenure_bands = sorted(df_processed['Tenure Band'].unique().dropna().tolist())
    selected_tenure_bands = st.sidebar.multiselect("Tenure Band Range", options=tenure_bands, default=tenure_bands)
    
    st.sidebar.markdown("<div class=\"sidebar-divider\"></div>", unsafe_allow_html=True)
    
    # Demographics Filters
    st.sidebar.markdown("<p style='font-size:0.8rem; font-weight:700; color:#718096; margin-bottom:5px; text-transform:uppercase;'>Demographics</p>", unsafe_allow_html=True)
    genders = sorted(df_processed['Gender'].unique().tolist())
    selected_genders = st.sidebar.multiselect("Gender Selection", options=genders, default=genders)
    
    seniors = sorted(df_processed['Senior Citizen'].unique().tolist())
    selected_seniors = st.sidebar.multiselect("Senior Citizen Status", options=seniors, default=seniors)
    
    # Filter dataset dynamically
    df_filtered = df_processed[
        (df_processed['Contract'].isin(selected_contracts)) &
        (df_processed['Payment Method'].isin(selected_payments)) &
        (df_processed['Internet Service'].isin(selected_internet)) &
        (df_processed['Gender'].isin(selected_genders)) &
        (df_processed['Senior Citizen'].isin(selected_seniors)) &
        (df_processed['Tenure Band'].isin(selected_tenure_bands))
    ]
    
    # ==========================================
    # Main Dashboard Page Execution
    # ==========================================
    
    # Header Banner text
    st.markdown("<h1 style='color: #FFFFFF; font-weight: 800; font-size: 2.3rem; margin-bottom: 2px;'>📊 Customer Churn Analysis Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='font-size: 1.05rem; color: #AEB9E1; margin-bottom: 25px;'>An executive BI workspace tracking subscriber loyalty profiles & financial attrition indicators.</p>", unsafe_allow_html=True)
    st.markdown("<hr style='border: 0; border-top: 1px solid #233041; margin-top: 10px; margin-bottom: 20px;' />", unsafe_allow_html=True)
    
    if df_filtered.empty:
        st.error("⚠️ Filter subset yields no matching records. Adjust sidebar selectors to verify graphs.")
    else:
        # Calculate Primary KPIs
        total_customers, churn_rate, avg_monthly_charges, avg_tenure = calculate_kpis(df_filtered)
        
        # 1. 📊 Executive Summary Row
        st.markdown("<div class='section-header'>📊 Executive Summary</div>", unsafe_allow_html=True)
        
        kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
        with kpi_col1:
            st.markdown(f"""
            <div class="kpi-card kpi-cust">
                <div class="kpi-icon">👥</div>
                <div class="kpi-data">
                    <div class="kpi-title">Total Customers</div>
                    <div class="kpi-value">{total_customers:,}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with kpi_col2:
            st.markdown(f"""
            <div class="kpi-card kpi-churn">
                <div class="kpi-icon">📉</div>
                <div class="kpi-data">
                    <div class="kpi-title">Churn Rate</div>
                    <div class="kpi-value">{churn_rate:.1f}%</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with kpi_col3:
            st.markdown(f"""
            <div class="kpi-card kpi-charges">
                <div class="kpi-icon">💰</div>
                <div class="kpi-data">
                    <div class="kpi-title">Avg Monthly Bill</div>
                    <div class="kpi-value">${avg_monthly_charges:.2f}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
        with kpi_col4:
            st.markdown(f"""
            <div class="kpi-card kpi-tenure">
                <div class="kpi-icon">📅</div>
                <div class="kpi-data">
                    <div class="kpi-title">Avg Tenure</div>
                    <div class="kpi-value">{avg_tenure:.1f} mos</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
        # Active Filters Scope indicator (Rendered on main page in Executive Summary info block)
        st.markdown(f"""
        <div class="filter-badge-card">
            <strong>Cohort Filter Context:</strong> {total_customers:,} subscribers showing.<br>
            <strong>Applied Criteria:</strong> 
            Contract (<code>{', '.join(selected_contracts)}</code>) | 
            Internet (<code>{', '.join(selected_internet)}</code>) | 
            Payments (<code>{', '.join(selected_payments)}</code>) | 
            Tenure Bands (<code>{', '.join(selected_tenure_bands)}</code>) | 
            Gender (<code>{', '.join(selected_genders)}</code>) | 
            Seniors (<code>{', '.join(selected_seniors)}</code>)
        </div>
        """, unsafe_allow_html=True)
        
        # RENDER DASHBOARD GRAPHICS IN A TWO-COLUMN GRID TO FIT 1.5-2 SCREEN WIDTHS
        grid_col1, grid_col2 = st.columns(2)
        
        with grid_col1:
            # Customer Overview Section
            st.markdown("<div class='section-header'>📈 Customer Overview</div>", unsafe_allow_html=True)
            st.markdown('<div class="viz-card">', unsafe_allow_html=True)
            # Chart: Churn by Tenure Band
            fig_tenure_band = plot_categorical_churn(df_filtered, 'Tenure Band', 'Tenure Band Segmentations', 'Tenure Band Ranges')
            st.pyplot(fig_tenure_band)
            st.markdown("""
            <div class="info-box">
                <div class="info-title">💡 Business Insight: Tenure Categories</div>
                <p class="info-text">Churn is heavily front-loaded. Customers who survive the critical first year (0-12 months) showcase significantly higher customer lifetime values (LTV), highlighting the need for immediate onboarding care.</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Revenue & Charges Section
            st.markdown("<div class='section-header'>💰 Revenue & Charges</div>", unsafe_allow_html=True)
            st.markdown('<div class="viz-card">', unsafe_allow_html=True)
            # Chart: Monthly Charges vs Churn
            fig_charges = plot_monthly_charges_boxplot(df_filtered)
            st.pyplot(fig_charges)
            st.markdown("""
            <div class="info-box" style="border-left-color: #F4B400;">
                <div class="info-title">💡 Business Insight: Attrition vs Bills</div>
                <p class="info-text">
                    Churned subscribers show a significantly higher median monthly charges (~$80) compared to active loyal customers (~$65), confirming pricing fatigue is a critical driver of churn.
                </p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
        with grid_col2:
            # Churn Risk Analysis Section
            st.markdown("<div class='section-header'>📉 Churn Risk Analysis</div>", unsafe_allow_html=True)
            st.markdown('<div class="viz-card">', unsafe_allow_html=True)
            # Chart: Churn by Contract Type
            fig_contract = plot_categorical_churn(df_filtered, 'Contract', 'Contract Type', 'Contract Type')
            st.pyplot(fig_contract)
            st.markdown("""
            <div class="info-box">
                <div class="info-title">💡 Business Insight: Contracts</div>
                <p class="info-text">Customers on Month-to-Month plans exhibit extremely high churn rates compared to long-term (1-Year or 2-Year) agreements. Shifting customers to longer contracts serves as a highly protective churn barrier.</p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Correlation Analysis Section
            st.markdown("<div class='section-header'>📊 Correlation Analysis</div>", unsafe_allow_html=True)
            st.markdown('<div class="viz-card">', unsafe_allow_html=True)
            # Chart: Correlation Heatmap
            fig_corr = plot_correlation_heatmap(df_filtered)
            st.pyplot(fig_corr)
            st.markdown("""
            <div class="info-box" style="border-left-color: #4F8BF9;">
                <div class="info-title">💡 Business Insight: Feature Correlations</div>
                <p class="info-text">
                    Tenure correlates negatively with Churn (-0.35), while Monthly Charges correlate positively (0.19), confirming relationship length and price sensitivity are main churn drivers.
                </p>
            </div>
            """, unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
        # 6. 💡 Business Insights Section (Full Width below grid)
        st.markdown("<div class='section-header'>💡 Business Insights</div>", unsafe_allow_html=True)
        st.markdown("""
        <div class="info-box" style="border-left-color: #4F8BF9; margin-bottom: 20px;">
            <div class="info-title" style="color: #4F8BF9; font-size: 1.05rem;">💡 1. Strategic Recommendations for Contract Management</div>
            <p class="info-text">
                <strong>Shift Month-to-Month to Long-Term Agreements:</strong> Customers on month-to-month terms exhibit extreme churn. Establish campaigns to move them to 1-Year or 2-Year contracts through loyalty discounts.
            </p>
        </div>
        
        <div class="info-box" style="border-left-color: #00C2A8; margin-bottom: 20px;">
            <div class="info-title" style="color: #00C2A8; font-size: 1.05rem;">💡 2. Autopay Conversion Program</div>
            <p class="info-text">
                <strong>Target Non-Automatic Payments:</strong> Electronic check users show high attrition rates. Incentivize shifts to secure Bank Transfers or Credit Card Autopay via transactional fee waivers or micro-invoice credits.
            </p>
        </div>
        
        <div class="info-box" style="border-left-color: #F4B400; margin-bottom: 30px;">
            <div class="info-title" style="color: #F4B400; font-size: 1.05rem;">💡 3. Fiber Optic Billing Audits</div>
            <p class="info-text">
                <strong>Price Elasticity Check on Fiber Optic Core Packages:</strong> High churn observed in fiber service calls for pricing reviews. Check if customer attrition is billing-related or service quality-related.
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # 7. Core Footer Section
        st.markdown(f"""
        <div class="footer-container">
            <div class="footer-title">Customer Churn Analysis Dashboard</div>
            <div>Python • Pandas • Streamlit • Matplotlib • Seaborn</div>
            <div style="margin-top:5px;">Created by <span class="footer-author">Nancy Pandey</span></div>
        </div>
        """, unsafe_allow_html=True)
