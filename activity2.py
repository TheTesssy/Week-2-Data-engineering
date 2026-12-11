
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.backends.backend_pdf import PdfPages

# Load cleaned dataset
df = pd.read_csv("global_freelancers_cleaned.csv")

# Create one PDF containing all five visualisations
with PdfPages("activity2_visualisations.pdf") as pdf:

    # CHART 1: Histogram of Age
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.hist(df["age"], bins=20, edgecolor="black")
    ax.set_title("Distribution of Freelancer Ages")
    ax.set_xlabel("Age")
    ax.set_ylabel("Number of Freelancers")
    fig.text(0.08, 0.02,
             "Insight: The highest concentration of freelancers is within the 40–42 age range.")
    fig.tight_layout(rect=[0, 0.08, 1, 1])
    pdf.savefig(fig)
    plt.close(fig)

    # CHART 2: Top 10 Countries
    top_countries = df["country"].value_counts().head(10)

    fig, ax = plt.subplots(figsize=(10, 6))
    top_countries.plot(kind="bar", ax=ax, edgecolor="black")
    ax.set_title("Top 10 Countries by Number of Freelancers")
    ax.set_xlabel("Country")
    ax.set_ylabel("Number of Freelancers")
    ax.tick_params(axis="x", rotation=45)
    fig.text(0.08, 0.02,
             "Insight: South Korea has the highest number of freelancers among the top 10 countries.")
    fig.tight_layout(rect=[0, 0.08, 1, 1])
    pdf.savefig(fig)
    plt.close(fig)

    # CHART 3: Scatter Plot
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(df["years_of_experience"],
               df["hourly_rate (USD)"], alpha=0.6)
    ax.set_title("Years of Experience vs Hourly Rate")
    ax.set_xlabel("Years of Experience")
    ax.set_ylabel("Hourly Rate (USD)")
    fig.text(0.08, 0.02,
             "Insight: There is no clear positive relationship between experience and hourly rates.")
    fig.tight_layout(rect=[0, 0.08, 1, 1])
    pdf.savefig(fig)
    plt.close(fig)

    # CHART 4: Box Plot
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.boxplot(df["hourly_rate (USD)"])
    ax.set_title("Distribution of Freelancer Hourly Rates")
    ax.set_ylabel("Hourly Rate (USD)")
    fig.text(0.08, 0.02,
             "Insight: Hourly rates range from $20 to $100, with a median of $40 and no visible outliers.")
    fig.tight_layout(rect=[0, 0.08, 1, 1])
    pdf.savefig(fig)
    plt.close(fig)

    # CHART 5: Correlation Heatmap
    numeric_df = df.select_dtypes(include="number")

    fig, ax = plt.subplots(figsize=(10, 7))
    sns.heatmap(numeric_df.corr(),
                annot=True,
                cmap="coolwarm",
                fmt=".2f",
                ax=ax)
    ax.set_title("Correlation Heatmap of Numerical Features")
    fig.text(0.08, 0.02,
             "Insight: Hourly rate and annual earning potential have perfect positive correlation (1.00), while age and experience have moderate positive correlation (0.60).")
    fig.tight_layout(rect=[0, 0.08, 1, 1])
    pdf.savefig(fig)
    plt.close(fig)

print("All five visualisations saved successfully!")
print("PDF file: activity2_visualisations.pdf")
