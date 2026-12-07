# Self Reflection Questions 
# 1. The charts are simple and easy to understand, I am confident that only looking at either of them for 10 seconds would be enough time. 
# 2. Q1: Top region’s revenue is $60000 and its percentage above the average region.
# Q2: Peak month’s revenue is around $20000 in December and its percentage above average monthly revenue.
# Q3: Mean and median order size, their percentage difference, and skewness with an interpretation.
# 3. The formatting for the charts took some time to get down, with a few times the charts combining and building off the last into a conglomerate. Then there was also some issues in executing the file as things such as matplotlib and pandas needing to be manually imported. But other than that it was fairly straight forward.

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


WORK_DIR = Path(__file__).resolve().parent
DATA_FILE = WORK_DIR / "data" / "clean_sales.csv"
CHART_DIR = WORK_DIR / "charts"
MONTH_NAMES = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]


def load_sales() -> pd.DataFrame:
    """Load and validate the cleaned sales data needed by these exercises."""
    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Missing {DATA_FILE}. Copy clean_sales.csv from Lab 14 into data/."
        )

    df = pd.read_csv(DATA_FILE)
    required_columns = {"region", "revenue", "order_date"}
    missing = required_columns.difference(df.columns)
    if missing:
        raise ValueError(f"clean_sales.csv is missing columns: {', '.join(sorted(missing))}")

    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["region", "revenue", "order_date"]).copy()
    if df.empty:
        raise ValueError("No rows have valid region, revenue, and order_date values.")
    return df

# EXERCISE 1 
def exercise_1(df: pd.DataFrame) -> None:
    """Q1: Which region generated the most revenue?"""
    revenue_by_region = (
        df.groupby("region")["revenue"]
        .sum()
        .reset_index()
        .sort_values("revenue", ascending=False)
    )

    # Business question: Which region generated the most revenue?
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(
        data=revenue_by_region,
        x="region",
        y="revenue",
        color="#4C78A8",
        ax=ax,
    )
    # Q5: Seaborn supplies a polished default style with less styling code than matplotlib.
    ax.set_title("Total Revenue by Region")
    ax.set_xlabel("Region")
    ax.set_ylabel("Total revenue ($)")
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "q1_revenue_by_region.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    top = revenue_by_region.iloc[0]
    print(
        f"Q1: {top['region']} is the top region, with ${top['revenue']:,.2f} in revenue."
    )

# EXERCISE 2
def exercise_2(df: pd.DataFrame) -> None:
    """Q2: Which month had the strongest revenue, and how far above average?"""
    df["month"] = df["order_date"].dt.month
    monthly_revenue = (
        df.groupby("month")["revenue"].sum().reindex(range(1, 13), fill_value=0)
    )

    # Business question: Which months are strongest for revenue planning?
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(range(1, 13), monthly_revenue.values, marker="o", linewidth=2, color="#1874A5")
    ax.set_xticks(range(1, 13), MONTH_NAMES)
    ax.set_title("Monthly Revenue Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Total revenue ($)")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "q2_monthly_trend.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    peak_month = int(monthly_revenue.idxmax())
    average_monthly_revenue = monthly_revenue.mean()
    percent_above_average = (
        (monthly_revenue.loc[peak_month] / average_monthly_revenue - 1) * 100
        if average_monthly_revenue != 0
        else 0.0
    )
    print(
        f"Q2: {MONTH_NAMES[peak_month - 1]} is the peak month, "
        f"{percent_above_average:.1f}% above the average monthly revenue."
    )

# EXERCISE 3 
def exercise_3(df: pd.DataFrame) -> None:
    """Q3: How are individual order amounts distributed?"""
    mean_order_size = df["revenue"].mean()
    median_order_size = df["revenue"].median()
    skewness = df["revenue"].skew()

    # Business question: Are order values concentrated or spread across a wide range?
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(df["revenue"], bins=20, color="#55A868", edgecolor="white")
    ax.set_title("Order Size Distribution")
    ax.set_xlabel("Order revenue ($)")
    ax.set_ylabel("Number of orders")
    fig.tight_layout()
    fig.savefig(CHART_DIR / "q3_order_distribution.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    print(f"Q3: Median order size = ${median_order_size:,.2f}")
    print(f"Q3: Mean order size = ${mean_order_size:,.2f}")
    if skewness > 0.5:
        shape = "right-skewed"
        meaning = "a few large orders pull the mean up, so the median better reflects a typical order"
    elif skewness < -0.5:
        shape = "left-skewed"
        meaning = "a few small orders pull the mean down, so the median better reflects a typical order"
    else:
        shape = "approximately symmetric"
        meaning = "the mean and median should be similar, so either can describe a typical order"
    print(f"Q3: The distribution is {shape}; {meaning}.")


# EXERCISE 4
def exercise_4(df: pd.DataFrame) -> None:
    """Q4: Which weekdays bring in the most sales for staffing and promotion planning?"""
    weekday_names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    weekday_revenue = (
        df.assign(weekday=df["order_date"].dt.dayofweek)
        .groupby("weekday")["revenue"]
        .sum()
        .reindex(range(7), fill_value=0)
    )

    # Business question: Which weekdays contribute most to revenue for staffing and promotion planning?
    # A bar chart suits this question because weekdays are discrete categories whose totals are easy to compare.
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(weekday_names, weekday_revenue.values, color="#E6863B")
    ax.set_title("Total Revenue by Day of Week")
    ax.set_xlabel("Day of week")
    ax.set_ylabel("Total revenue ($)")
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    fig.savefig(CHART_DIR / "q4_custom.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    strongest_day = weekday_names[int(weekday_revenue.values.argmax())]
    print(f"Q4: {strongest_day} has the highest total revenue, useful for staffing and promotion planning.")


# EXERCISE 6
def exercise_6(df: pd.DataFrame) -> None:
    """Q6: Which regions lead in order volume and average order value?"""
    region_summary = (
        df.groupby("region")
        .agg(total_revenue=("revenue", "sum"), order_count=("revenue", "size"))
    )
    region_summary["average_order_value"] = (
        region_summary["total_revenue"] / region_summary["order_count"]
    )
    print("Q6: Revenue, order count, and average order value by region:")
    print(region_summary.sort_values("total_revenue", ascending=False).to_string())

    most_orders = region_summary["order_count"].idxmax()
    highest_aov = region_summary["average_order_value"].idxmax()
    # Q6 answer: the following data-driven sentence names the region with the most orders
    # and the region with the highest average order value (total revenue / order count).
    print(
        f"Q6: {most_orders} has the most orders ({region_summary.loc[most_orders, 'order_count']:,}); "
        f"{highest_aov} has the highest average order value "
        f"(${region_summary.loc[highest_aov, 'average_order_value']:,.2f})."
    )

# EXERCISE 7
def main() -> None:
    CHART_DIR.mkdir(parents=True, exist_ok=True)
    sales = load_sales()
    exercise_1(sales)
    exercise_2(sales)
    exercise_3(sales)
    exercise_4(sales)
    exercise_6(sales)
    print(f"Charts saved in {CHART_DIR}")


if __name__ == "__main__":
    main()

















