"""
The script contains the following in order:
- libraries
- import and cleaning of annual total GHG dataset for Germany, France, Italy and Spain in period 1990-2023
- import and cleaning of annual total population by 1st January in the same period for the above countries
- merging of the two datasets
- Calculation of GHG emissions per capita for each country and each year of the observed period
- A graphic of the trend for the GHG emissions per capita for each country during the observed period
- A bar char of the percentage reduction from 1990 to 2023 of the GHG emissions per capita for each country

- Note: the 1990 annual French population was not available in the used Eurostat population dataset.
-       The observed value has been selected from the website https://www.macrotrends.net/global-metrics/countries/fra/france/population,
        corresponding to 58261012 millions of people
"""

import pandas as pd
import matplotlib.pyplot as plt

# GHG annual total emissions dataset import and analysis
df_GHG = pd.read_csv("Data/GHGemis_tot_GE_FR_IT_SP.csv",
                 sep = ",",
                 usecols=["Unit of measure", "Air pollutants and greenhouse gases", 
                          "Source sectors for greenhouse gas emissions (Common reporting format, UNFCCC)", 
                          "geo", "Geopolitical entity (reporting)", "TIME_PERIOD", "OBS_VALUE"])

df_GHG.rename(columns={"Unit of measure": "Unit", 
                   "Air pollutants and greenhouse gases":"Air pollutants and GHG",
                   "Source sectors for greenhouse gas emissions (Common reporting format, UNFCCC)":"Source sectors for GHG emissions",
                   "Geopolitical entity (reporting)":"Country",
                   "TIME_PERIOD":"Year",
                   "OBS_VALUE":"GHG_VALUE"}, 
                   inplace=True)

print(df_GHG.info())
print(df_GHG.head(5))

# Missing values
print(df_GHG.isna().sum()) #no missing values

df_GHG = df_GHG.sort_values('Year')


# Annual total population by 1st January dataset import and analysis
df_pop = pd.read_csv("Data/poptot_GE_FR_IT_SP.csv",
                 sep = ",",
                 usecols=["Unit of measure", "Age class", "Sex", "geo", 
                          "Geopolitical entity (reporting)", "TIME_PERIOD", "OBS_VALUE"])

df_pop.rename(columns={"Unit of measure": "Unit", 
                   "Geopolitical entity (reporting)":"Country",
                   "TIME_PERIOD":"Year",
                   "OBS_VALUE":"POP_VALUE"}, 
                   inplace=True)

print(df_pop.info())
print(df_pop.head(5))

# Missing values
print(df_pop.isna().sum()) #no missing values

# Adding Year 1990 for France in the population dataset
df_pop = pd.concat([df_pop,
    pd.DataFrame([{
        "Unit": "Number",
        "Age class": "Total",
        "Sex": "Total",
        "geo": "FR",
        "Country": "France",
        "Year": 1990,
        "POP_VALUE": 58261012
    }])
], ignore_index=True)

df_pop = df_pop.sort_values('Year')


# Merging df_GHG and df_pop
df_GHG_pop = pd.merge(df_GHG, df_pop, 
                      on=["geo", "Country", "Year"], 
                      how="inner", 
                      suffixes=('_GHG', '_pop'))
print(df_GHG_pop.info())
print(df_GHG_pop.head(5))


# Calculating GHG emissions per capita(total GHG/total population)
df_GHG_pop["tCO2em_cap"] = df_GHG_pop["GHG_VALUE"]/df_GHG_pop["POP_VALUE"] 

# Exporting df_GHG_pop
df_GHG_pop.to_csv("Output/merge_GHGemis_pop_GE_FR_IT_SP.csv")


# Trend GHG emissions per capita graphic
oldest_year = df_GHG_pop['Year'].min()
latest_year = df_GHG_pop['Year'].max()
ghg_emissions_per_capita_pivot = df_GHG_pop.pivot(index='Year', columns='Country', values='tCO2em_cap')

ax = ghg_emissions_per_capita_pivot.plot(xticks=ghg_emissions_per_capita_pivot.index, 
                                         ylabel='Thousand tonnes of CO2 equivalent per capita', 
                                         title = 'GHG emissions per capita[1990-2023]')

plt.xticks(range(oldest_year, latest_year + 1, 5))
plt.grid(True, linestyle='--', alpha=0.5)
plt.savefig("Output/GHG_emission_capita_trend_GE_FR_IT_SP.png")
plt.show()


# Percent change from 1990 to 2023 for each country: graphic
pct_change = - (ghg_emissions_per_capita_pivot.loc[latest_year] - 
              ghg_emissions_per_capita_pivot.loc[oldest_year]
              ) / ghg_emissions_per_capita_pivot.loc[oldest_year]

pct_change.sort_values()
for country, value in pct_change.items():
    print(f"{country}'s GHG emission per capita percentage reduction from 1990 to 2023: {value:.2%}")


ax_bar = pct_change.plot(kind='bar', 
                         ylabel='[Reduction in %]',
                         title = 'Reduction in GHG emissions per capita from 1990 to 2023')

ax_bar.set_xticklabels(ax_bar.get_xticklabels(), rotation=0)

plt.axhline(0, color='black', linewidth=1)
plt.tight_layout()
plt.savefig("Output/GHG_emission_capita_var_perc_GE_FR_IT_SP.png")
plt.show()