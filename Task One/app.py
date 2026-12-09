
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Laptop Dataset Dashboard",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. CUSTOM CSS
# =========================================================

st.markdown("""
<style>
    .main {
        background-color: #f8fafc;
    }

    .block-container {
        padding-top: 2rem;
    }

    h1 {
        color: #172554;
    }

    h2, h3 {
        color: #1e293b;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e2e8f0;
        padding: 18px;
        border-radius: 12px;
    }

    div[data-testid="stMetricLabel"] {
        color: #475569;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. LOAD DATASET
# =========================================================

DATA_PATH = Path(
    r"D:\Devixo Projects\Task One\Dataset\laptop_dataset_cleaned.csv"
)


@st.cache_data
def load_data(path):

    data = pd.read_csv(path)

    numeric_columns = [
        "price_euros",
        "ram",
        "weight",
        "inches"
    ]

    for col in numeric_columns:
        if col in data.columns:
            data[col] = pd.to_numeric(
                data[col],
                errors="coerce"
            )

    return data


st.title("💻 Laptop Dataset Analysis Dashboard")

st.markdown(
    "An interactive dashboard for exploring laptop prices, "
    "brands, specifications and market patterns."
)

st.divider()


if not DATA_PATH.exists():

    st.error(
        f"Dataset file not found: {DATA_PATH}"
    )

    st.stop()


df = load_data(str(DATA_PATH))


# =========================================================
# 4. DATASET OVERVIEW
# =========================================================

st.header("📊 Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Records",
        f"{df.shape[0]:,}"
    )

with col2:
    st.metric(
        "Total Columns",
        df.shape[1]
    )

with col3:
    if "company" in df.columns:
        st.metric(
            "Total Companies",
            df["company"].nunique()
        )

with col4:
    if "type_name" in df.columns:
        st.metric(
            "Laptop Categories",
            df["type_name"].nunique()
        )


with st.expander("View Dataset Information"):

    st.subheader("Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    st.subheader("Column Data Types")

    dtype_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(
        dtype_df,
        use_container_width=True,
        hide_index=True
    )


st.divider()


# =========================================================
# 5. SIDEBAR FILTERS
# =========================================================

st.sidebar.title("🔍 Dashboard Filters")

filtered_df = df.copy()


# Company filter
if "company" in df.columns:

    companies = sorted(
        df["company"].dropna().unique().tolist()
    )

    selected_companies = st.sidebar.multiselect(
        "Select Company",
        options=companies,
        default=companies
    )

    filtered_df = filtered_df[
        filtered_df["company"].isin(selected_companies)
    ]


# Laptop type filter
if "type_name" in df.columns:

    categories = sorted(
        df["type_name"].dropna().unique().tolist()
    )

    selected_categories = st.sidebar.multiselect(
        "Select Laptop Category",
        options=categories,
        default=categories
    )

    filtered_df = filtered_df[
        filtered_df["type_name"].isin(selected_categories)
    ]


# Operating system filter
if "operating_system" in df.columns:

    operating_systems = sorted(
        df["operating_system"].dropna().unique().tolist()
    )

    selected_os = st.sidebar.multiselect(
        "Select Operating System",
        options=operating_systems,
        default=operating_systems
    )

    filtered_df = filtered_df[
        filtered_df["operating_system"].isin(selected_os)
    ]


# Price range filter
if "price_euros" in df.columns:

    min_price = float(df["price_euros"].min())
    max_price = float(df["price_euros"].max())

    selected_price = st.sidebar.slider(
        "Price Range (€)",
        min_value=min_price,
        max_value=max_price,
        value=(min_price, max_price),
        step=10.0
    )

    filtered_df = filtered_df[
        filtered_df["price_euros"].between(
            selected_price[0],
            selected_price[1]
        )
    ]


# RAM filter
if "ram" in df.columns:

    ram_options = sorted(
        df["ram"].dropna().unique().tolist()
    )

    selected_ram = st.sidebar.multiselect(
        "Select RAM (GB)",
        options=ram_options,
        default=ram_options
    )

    filtered_df = filtered_df[
        filtered_df["ram"].isin(selected_ram)
    ]


st.sidebar.divider()

if st.sidebar.button(
    "Reset All Filters",
    use_container_width=True
):
    st.cache_data.clear()
    st.rerun()


# =========================================================
# 6. FILTERED DATASET KPIs
# =========================================================

st.header("📈 Key Performance Indicators")

if filtered_df.empty:

    st.warning(
        "No records match the selected filters. "
        "Please adjust your filters."
    )

    st.stop()


col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Filtered Laptops",
        f"{len(filtered_df):,}"
    )

with col2:

    avg_price = filtered_df["price_euros"].mean()

    st.metric(
        "Average Price",
        f"€{avg_price:,.2f}"
    )

with col3:

    highest_price = filtered_df["price_euros"].max()

    st.metric(
        "Maximum Price",
        f"€{highest_price:,.2f}"
    )

with col4:

    lowest_price = filtered_df["price_euros"].min()

    st.metric(
        "Minimum Price",
        f"€{lowest_price:,.2f}"
    )


st.caption(
    "KPIs and visualizations below are calculated using the "
    "currently filtered dataset."
)

st.divider()


# =========================================================
# 7. PRICE DISTRIBUTION
# =========================================================

st.header("💰 Laptop Price Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Price Distribution")

    fig = px.histogram(
        filtered_df,
        x="price_euros",
        nbins=30,
        title="Distribution of Laptop Prices",
        labels={
            "price_euros": "Laptop Price (€)",
            "count": "Number of Laptops"
        },
        color_discrete_sequence=["#2563eb"]
    )

    fig.update_layout(
        bargap=0.1,
        height=400
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


with col2:

    st.subheader("Average Price by Company")

    if "company" in filtered_df.columns:

        company_prices = (
            filtered_df.groupby("company")["price_euros"]
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig = px.bar(
            company_prices,
            x="company",
            y="price_euros",
            title="Average Laptop Price by Company",
            labels={
                "company": "Company",
                "price_euros": "Average Price (€)"
            },
            color="price_euros",
            color_continuous_scale="Blues"
        )

        fig.update_layout(height=400)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =========================================================
# 8. LAPTOP CATEGORY ANALYSIS
# =========================================================

st.divider()

st.header("🏷️ Laptop Category Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Laptop Category Distribution")

    if "type_name" in filtered_df.columns:

        category_counts = (
            filtered_df["type_name"]
            .value_counts()
            .reset_index()
        )

        category_counts.columns = [
            "Category",
            "Count"
        ]

        fig = px.pie(
            category_counts,
            names="Category",
            values="Count",
            title="Laptop Types Distribution",
            hole=0.4
        )

        fig.update_layout(height=400)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


with col2:

    st.subheader("Average Price by Laptop Type")

    if "type_name" in filtered_df.columns:

        category_prices = (
            filtered_df.groupby("type_name")["price_euros"]
            .mean()
            .sort_values(ascending=False)
            .reset_index()
        )

        fig = px.bar(
            category_prices,
            x="type_name",
            y="price_euros",
            title="Average Price by Laptop Type",
            labels={
                "type_name": "Laptop Category",
                "price_euros": "Average Price (€)"
            },
            color="price_euros",
            color_continuous_scale="Viridis"
        )

        fig.update_layout(height=400)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =========================================================
# 9. RAM VS PRICE
# =========================================================

st.divider()

st.header("🧠 Hardware Specifications Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("RAM vs Laptop Price")

    if "ram" in filtered_df.columns:

        fig = px.scatter(
            filtered_df,
            x="ram",
            y="price_euros",
            color="company",
            hover_data=[
                col for col in [
                    "product",
                    "type_name",
                    "weight"
                ]
                if col in filtered_df.columns
            ],
            title="Relationship Between RAM and Price",
            labels={
                "ram": "RAM (GB)",
                "price_euros": "Price (€)"
            }
        )

        fig.update_layout(height=450)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


with col2:

    st.subheader("Screen Size vs Laptop Price")

    if "inches" in filtered_df.columns:

        screen_prices = (
            filtered_df.groupby("inches")["price_euros"]
            .mean()
            .reset_index()
            .sort_values("inches")
        )

        fig = px.line(
            screen_prices,
            x="inches",
            y="price_euros",
            markers=True,
            title="Average Price by Screen Size",
            labels={
                "inches": "Screen Size (Inches)",
                "price_euros": "Average Price (€)"
            }
        )

        fig.update_layout(height=450)

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =========================================================
# 10. PRICE BOXPLOT
# =========================================================

st.divider()

st.header("📦 Price Distribution by Category")

if "type_name" in filtered_df.columns:

    fig = px.box(
        filtered_df,
        x="type_name",
        y="price_euros",
        color="type_name",
        title="Laptop Price Variation by Category",
        labels={
            "type_name": "Laptop Category",
            "price_euros": "Price (€)"
        }
    )

    fig.update_layout(
        height=500,
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# =========================================================
# 11. CORRELATION HEATMAP
# =========================================================

st.divider()

st.header("🔥 Correlation Analysis")

numeric_df = filtered_df.select_dtypes(
    include=np.number
)

# Remove identifier columns
numeric_df = numeric_df[
    [
        col for col in numeric_df.columns
        if "id" not in col.lower()
    ]
]

if len(numeric_df.columns) >= 2:

    correlation = numeric_df.corr()

    fig = px.imshow(
        correlation,
        text_auto=".2f",
        aspect="auto",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Correlation Heatmap of Numerical Features"
    )

    fig.update_layout(height=550)

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    st.info(
        "Correlation ranges from -1 to +1. Positive values "
        "indicate positive linear relationships, while negative "
        "values indicate negative linear relationships. "
        "Correlation does not prove causation."
    )

else:

    st.warning(
        "Not enough numerical columns to calculate correlation."
    )


# =========================================================
# 12. SUMMARY STATISTICS
# =========================================================

st.divider()

st.header("📋 Summary Statistics")

st.dataframe(
    filtered_df.describe(include="all").T,
    use_container_width=True
)


# =========================================================
# 13. AUTOMATIC KEY INSIGHTS
# =========================================================

st.divider()

st.header("💡 Key Insights")

insights = []

# Average price
insights.append(
    f"The average laptop price in the filtered dataset is "
    f"€{filtered_df['price_euros'].mean():,.2f}."
)

# Company insights
if "company" in filtered_df.columns:

    company_counts = filtered_df["company"].value_counts()

    company_prices = (
        filtered_df.groupby("company")["price_euros"]
        .mean()
    )

    if not company_counts.empty:

        insights.append(
            f"{company_counts.idxmax()} is the most represented "
            f"company with {company_counts.max()} laptop records."
        )

    if not company_prices.empty:

        insights.append(
            f"{company_prices.idxmax()} has the highest average "
            f"laptop price (€{company_prices.max():,.2f})."
        )

        insights.append(
            f"{company_prices.idxmin()} has the lowest average "
            f"laptop price (€{company_prices.min():,.2f})."
        )


# Category insights
if "type_name" in filtered_df.columns:

    category_counts = filtered_df["type_name"].value_counts()

    category_prices = (
        filtered_df.groupby("type_name")["price_euros"]
        .mean()
    )

    if not category_counts.empty:

        insights.append(
            f"{category_counts.idxmax()} is the most common "
            f"laptop category with {category_counts.max()} records."
        )

    if not category_prices.empty:

        insights.append(
            f"{category_prices.idxmax()} has the highest average "
            f"price among laptop categories "
            f"(€{category_prices.max():,.2f})."
        )


# RAM and price correlation
if "ram" in filtered_df.columns:

    ram_corr = filtered_df[
        ["ram", "price_euros"]
    ].corr().iloc[0, 1]

    if pd.notna(ram_corr):

        strength = (
            "strong" if abs(ram_corr) >= 0.70
            else "moderate" if abs(ram_corr) >= 0.40
            else "weak"
        )

        direction = (
            "positive" if ram_corr > 0
            else "negative" if ram_corr < 0
            else "no linear"
        )

        insights.append(
            f"RAM and price have a {strength} {direction} "
            f"correlation (r = {ram_corr:.3f})."
        )


# Price distribution
price_skew = filtered_df["price_euros"].skew()

if pd.notna(price_skew):

    if price_skew > 0.5:
        distribution = "right-skewed"
    elif price_skew < -0.5:
        distribution = "left-skewed"
    else:
        distribution = "approximately symmetric"

    insights.append(
        f"The laptop price distribution is {distribution} "
        f"(skewness = {price_skew:.3f})."
    )


for i, item in enumerate(insights, start=1):

    st.markdown(f"**{i}.** {item}")


# =========================================================
# 14. FILTERED DATASET
# =========================================================

st.divider()

st.header("📁 Filtered Dataset")

st.write(
    f"Showing {len(filtered_df)} records after applying filters."
)

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=400
)


# Download filtered CSV
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=csv_data,
    file_name="filtered_laptop_dataset.csv",
    mime="text/csv",
    use_container_width=True
)


# =========================================================
# 15. FOOTER
# =========================================================

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:gray;">
        Laptop Dataset Analysis Dashboard |
        Built with Python, Streamlit, Pandas and Plotly
    </div>
    """,
    unsafe_allow_html=True
)
