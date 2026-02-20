# Per Capita Greenhouse Gas Emissions in the Four Largest EU Countries (1990–2023)

The project examines the long-term trends of Greenhouse Gases (GHGs) emissions per capita of Germany, France, Italy, and Spain using official Eurostat data from 1990 to 2023. 
The countries were selected as they are the four most populated countries in the European Union (EU).

The purpose was to compare these countries' trends, identify which are converging, and which are reducing the GHGs emission per capita the most in the observed period.

## Data Source
Data for both population and GHG emissions was obtained from Eurostat.

The population dataset is available at [Population on 1 January by age and sex](https://doi.org/10.2908/DEMO_PJAN)

The GHGs dataset is available at [Greenhouse gas emissions by source sector](https://doi.org/10.2908/ENV_AIR_GGE)
- Unit of measurement: *Thousand tonnes*
- Sector selected: *Total green houses emissions*

Both datasets were filtered for the selected countries in the observed period, considering the total population without distinction of age and sex.

**Note**: the total population of France by 1st January is not available in the Eurostat data. The number was derived from the website [macrotrends](https://www.macrotrends.net/global-metrics/countries/fra/france/population).
Even though it is not an official primary statistical source, it was considered acceptable.

## Methodology
The analysis was conducted in Python using Pandas for data manipulation and Matplotlib for visualization.

Two visualizations were produced:
- Comparison of the selected countries' GHGs emissions per capita trends (1990-2023)
- Comparison of the selected countries' percentage reduction in GHGs emissions per capita from 1990 to 2023

## Key Findings
From the first graphic it is possible to see that all the selected countries are reducing the rate (total GHGs emissions/population). 
Particularly, Germany and France have always had a reduction trend in the observed period. Germany had a major drop from 1990 to 1991. 
While this project does not investigate causal relationships, it might be interesting to analyze the role that the German unification had in this decline.

Italy and Spain's trends start declining after 2007, with a previous stable or slight increased (especially Spain) trend. 
After 2007, it is clearly possible to observe the trend reduction. 

While Germany has the highest GHGs emissions per capita rate among the four most populated EU countries as of 2023, it is the country that has the biggest reduction in 
the rate in the observed period, as the second visualization shows. 
Reduction of GHGs emissions per capita for each country over the observed period:
- Germany: 56.65%
- France: 44.82%
- Italy: 38.70%
- Spain: 29.38%

These results indicate that Germany achieved the largest proportional reduction in per capita emissions over the observed period.
While it is true that the 1990-1991 drop has a huge influence on the final reduction, the first graphic shows that after 1996 Germany has consistently reduced the rate.
It might be interesting to analyze the major sources of such GHGs emissions and at what stage the selected countries are in terms of renewable energy production.

Furthermore, it is possible to notice how France, Italy and Spain are converging to a similar GHGs emissions per capita rate.

## Limitations

- The French 1990 population value was retrieved from a secondary source.
- The analysis focuses exclusively on per capita emissions and does not account for sectoral composition.
- No causal inference methods were applied.

## Repository Contents
- Data folder containing:
    - annual population of the selected countries over the observed period
    - annual GHGs emissions recorded of the selected countries over the observed period
- Output folder containing:
    - a dataset resulted from the merge of the two input datasets
    - two visualizations of the comparisons between the selected countries in terms of GHGs emissions per capita rate trend and
      percentage reduction in GHGs emissions per capita over the observed period
- Python analysis script
