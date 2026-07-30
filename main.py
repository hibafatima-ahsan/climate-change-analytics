from analyzer import (
    basic_analysis,
    highest_co2_country,
    lowest_co2_country,
    renewable_energy_ranking,
    forest_analysis,
    air_quality_analysis,
    temperature_analysis,
    yearly_analysis,
    country_analysis,
    generate_report
)

from utils import (
    load_data,
    dataset_info,
    preview_data,
    missing_values,
    statistical_summary
)

from analyzer import (
    basic_analysis,
    highest_co2_country,
    lowest_co2_country,
    renewable_energy_ranking,
    forest_analysis,
    air_quality_analysis,
    temperature_analysis,
    yearly_analysis,
    country_analysis
)

from visualization import (
    plot_co2_trend,
    plot_temperature_trend,
    plot_renewable_energy,
    plot_forest_area,
    plot_co2_pie,
    correlation_heatmap
)


FILE_PATH = "data/climate_data.csv"


def menu():
    print("\n" + "=" * 60)
    print("🌍 CLIMATE CHANGE ANALYTICS SYSTEM")
    print("=" * 60)

    print("1. Preview Dataset")
    print("2. Dataset Information")
    print("3. Missing Values")
    print("4. Statistical Summary")
    print("5. Basic Climate Analysis")
    print("6. Highest CO₂ Country")
    print("7. Lowest CO₂ Country")
    print("8. Renewable Energy Ranking")
    print("9. Forest Area Analysis")
    print("10. Air Quality Analysis")
    print("11. Temperature Analysis")
    print("12. Yearly Climate Analysis")
    print("13. Search Country")
    print("14. CO₂ Trend Graph")
    print("15. Temperature Trend Graph")
    print("16. Renewable Energy Graph")
    print("17. Forest Area Graph")
    print("18. CO₂ Pie Chart")
    print("19. Correlation Heatmap")
    print("20. Generate Analysis Report")
    print("0. Exit")


def main():

    df = load_data(FILE_PATH)

    if df is None:
        return

    while True:

        menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            preview_data(df)

        elif choice == "2":
            dataset_info(df)

        elif choice == "3":
            missing_values(df)

        elif choice == "4":
            statistical_summary(df)

        elif choice == "5":
            basic_analysis(df)

        elif choice == "6":
            highest_co2_country(df)

        elif choice == "7":
            lowest_co2_country(df)

        elif choice == "8":
            renewable_energy_ranking(df)

        elif choice == "9":
            forest_analysis(df)

        elif choice == "10":
            air_quality_analysis(df)

        elif choice == "11":
            temperature_analysis(df)

        elif choice == "12":
            yearly_analysis(df)

        elif choice == "13":

            country = input("Enter Country Name: ")
            country_analysis(df, country)

        elif choice == "14":
            plot_co2_trend(df)

        elif choice == "15":
            plot_temperature_trend(df)

        elif choice == "16":
            plot_renewable_energy(df)

        elif choice == "17":
            plot_forest_area(df)

        elif choice == "18":
            plot_co2_pie(df)

        elif choice == "19":
            correlation_heatmap(df)

        elif choice == "20":
            generate_report(df)

        elif choice == "0":

            print("\nThank you for using Climate Change Analytics!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()