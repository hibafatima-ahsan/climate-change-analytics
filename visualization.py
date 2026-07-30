import os
import matplotlib.pyplot as plt
import seaborn as sns


# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)


def plot_co2_trend(df):
    """
    Line chart showing average CO₂ emissions over the years.
    """

    yearly = df.groupby("Year")["CO2_Emissions"].mean()

    plt.figure(figsize=(8, 5))
    plt.plot(yearly.index, yearly.values, marker="o")

    plt.title("Average CO₂ Emissions Over the Years")
    plt.xlabel("Year")
    plt.ylabel("CO₂ Emissions (Mt)")
    plt.grid(True)

    plt.savefig("output/co2_trend.png")
    plt.show()


def plot_temperature_trend(df):
    """
    Line chart showing average temperature over the years.
    """

    yearly = df.groupby("Year")["Average_Temperature"].mean()

    plt.figure(figsize=(8, 5))
    plt.plot(yearly.index, yearly.values, marker="o")

    plt.title("Average Temperature Over the Years")
    plt.xlabel("Year")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)

    plt.savefig("output/temperature_trend.png")
    plt.show()


def plot_renewable_energy(df):
    """
    Bar chart of renewable energy by country.
    """

    renewable = (
        df.groupby("Country")["Renewable_Energy"]
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))
    plt.bar(renewable.index, renewable.values)

    plt.title("Renewable Energy by Country")
    plt.xlabel("Country")
    plt.ylabel("Renewable Energy (%)")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("output/renewable_energy.png")
    plt.show()


def plot_forest_area(df):
    """
    Bar chart showing forest area.
    """

    forest = (
        df.groupby("Country")["Forest_Area"]
        .mean()
        .sort_values(ascending=False)
    )

    plt.figure(figsize=(10, 6))
    plt.bar(forest.index, forest.values)

    plt.title("Forest Area by Country")
    plt.xlabel("Country")
    plt.ylabel("Forest Area (%)")

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("output/forest_area.png")
    plt.show()


def plot_co2_pie(df):
    """
    Pie chart of CO₂ emissions by country.
    """

    emissions = df.groupby("Country")["CO2_Emissions"].mean()

    plt.figure(figsize=(8, 8))

    plt.pie(
        emissions.values,
        labels=emissions.index,
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Average CO₂ Emissions by Country")

    plt.savefig("output/co2_pie.png")
    plt.show()


def correlation_heatmap(df):
    """
    Heatmap showing relationships between numeric columns.
    """

    numeric_df = df.select_dtypes(include="number")

    correlation = numeric_df.corr()

    plt.figure(figsize=(10, 7))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        linewidths=0.5
    )

    plt.title("Climate Data Correlation Heatmap")

    plt.tight_layout()

    plt.savefig("output/correlation_heatmap.png")
    plt.show()