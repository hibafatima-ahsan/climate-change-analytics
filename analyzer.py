import pandas as pd
import os

def basic_analysis(df):
    """
    Display basic climate statistics.
    """

    print("\n" + "=" * 60)
    print("🌍 BASIC CLIMATE ANALYSIS")
    print("=" * 60)

    print(f"Total Records : {len(df)}")
    print(f"Total Countries : {df['Country'].nunique()}")

    print(f"\nAverage CO₂ Emissions : {df['CO2_Emissions'].mean():.2f} Mt")
    print(f"Average Temperature : {df['Average_Temperature'].mean():.2f} °C")
    print(f"Average AQI : {df['Air_Quality_Index'].mean():.2f}")

    print(f"Highest CO₂ Emission : {df['CO2_Emissions'].max()} Mt")
    print(f"Lowest CO₂ Emission : {df['CO2_Emissions'].min()} Mt")


def highest_co2_country(df):
    """
    Display the country with the highest CO₂ emissions.
    """

    highest = df.loc[df["CO2_Emissions"].idxmax()]

    print("\n" + "=" * 50)
    print("🌍 HIGHEST CO₂ EMITTING COUNTRY")
    print("=" * 50)

    print(f"Country              : {highest['Country']}")
    print(f"Year                 : {highest['Year']}")
    print(f"CO₂ Emissions        : {highest['CO2_Emissions']} Mt")
    print(f"Temperature Change   : {highest['Temperature_Change']} °C")
    print(f"Forest Area          : {highest['Forest_Area']} %")
    print(f"Renewable Energy     : {highest['Renewable_Energy']} %")
    print(f"Population           : {highest['Population']} Million")
    print(f"Air Quality Index    : {highest['Air_Quality_Index']}")
    print(f"Rainfall             : {highest['Rainfall']} mm")
    print(f"Average Temperature  : {highest['Average_Temperature']} °C")

def lowest_co2_country(df):
    """
    Display the country with the lowest CO₂ emissions.
    """

    lowest = df.loc[df["CO2_Emissions"].idxmin()]

    print("\n🌱 Lowest CO₂ Emitting Country")
    print("-" * 40)
    print(lowest)


def renewable_energy_ranking(df):
    """
    Display countries ranked by renewable energy.
    """

    print("\n⚡ Renewable Energy Ranking")
    print("-" * 40)

    renewable = (
        df.groupby("Country")["Renewable_Energy"]
        .mean()
        .sort_values(ascending=False)
    )

    print(renewable)


def forest_analysis(df):
    """
    Display forest area statistics.
    """

    print("\n🌳 Forest Area Analysis")
    print("-" * 40)

    forest = (
        df.groupby("Country")["Forest_Area"]
        .mean()
        .sort_values(ascending=False)
    )

    print(forest)


def air_quality_analysis(df):
    """
    Display AQI ranking.
    Lower AQI = Better air quality.
    """

    print("\n💨 Air Quality Ranking")
    print("-" * 40)

    aqi = (
        df.groupby("Country")["Air_Quality_Index"]
        .mean()
        .sort_values()
    )

    print(aqi)


def temperature_analysis(df):
    """
    Average temperature by country.
    """

    print("\n🌡 Average Temperature")
    print("-" * 40)

    temp = (
        df.groupby("Country")["Average_Temperature"]
        .mean()
        .sort_values(ascending=False)
    )

    print(temp)


def yearly_analysis(df):
    """
    Average climate statistics for each year.
    """

    print("\n📅 Yearly Climate Analysis")
    print("-" * 40)

    yearly = (
        df.groupby("Year")[[
            "CO2_Emissions",
            "Average_Temperature",
            "Renewable_Energy",
            "Air_Quality_Index"
        ]]
        .mean()
    )

    print(yearly)


def country_analysis(df, country_name):
    """
    Display complete information for one country.
    """

    country = df[df["Country"].str.lower() == country_name.lower()]

    if country.empty:
        print("\n❌ Country not found.")
        return

    print("\n" + "=" * 60)
    print(f"🌍 {country_name.upper()} REPORT")
    print("=" * 60)

    print(country.to_string(index=False))
    print("\nStatistics")

    print(f"Average CO₂ : {country['CO2_Emissions'].mean():.2f}")
    print(f"Average Temperature : {country['Average_Temperature'].mean():.2f}")
    print(f"Average AQI : {country['Air_Quality_Index'].mean():.2f}")
    print(f"Average Forest Area : {country['Forest_Area'].mean():.2f}")
    print(f"Average Renewable Energy : {country['Renewable_Energy'].mean():.2f}")


def generate_report(df):
    """
    Generate a climate analysis report and save it as a text file.
    """

    os.makedirs("output", exist_ok=True)

    report_path = "output/analysis_report.txt"

    highest_co2 = df.loc[df["CO2_Emissions"].idxmax()]
    lowest_co2 = df.loc[df["CO2_Emissions"].idxmin()]

    renewable = (
        df.groupby("Country")["Renewable_Energy"]
        .mean()
        .idxmax()
    )

    forest = (
        df.groupby("Country")["Forest_Area"]
        .mean()
        .idxmax()
    )

    report = f"""
============================================================
            CLIMATE CHANGE ANALYSIS REPORT
============================================================

Total Records           : {len(df)}

Total Countries         : {df['Country'].nunique()}

Average CO₂ Emissions   : {df['CO2_Emissions'].mean():.2f} Mt

Average Temperature     : {df['Average_Temperature'].mean():.2f} °C

Average AQI             : {df['Air_Quality_Index'].mean():.2f}

Highest CO₂ Country     : {highest_co2['Country']}
Highest CO₂             : {highest_co2['CO2_Emissions']} Mt

Lowest CO₂ Country      : {lowest_co2['Country']}
Lowest CO₂              : {lowest_co2['CO2_Emissions']} Mt

Highest Renewable Energy Country
                        : {renewable}

Largest Forest Area Country
                        : {forest}

============================================================
Generated Successfully
============================================================
"""

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(report)

    print("\n✅ Report generated successfully!")
    print(f"📄 Saved at: {report_path}")