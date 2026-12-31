
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_json(r"C:\Users\Surface\Downloads\clean_countries_data.json")
#converts the json file into a pandas df 

# 1. Compare the populations of the 10 most populated countries and territories.
# A bar chart allows direct comparison of population across countries.
# We expressed them in millions to improve readability.

top_10 = df.sort_values("population", ascending=False).head(10)

plt.figure(figsize=(10, 5))
plt.bar(top_10["names_common"], top_10["population"] / 1_000_000)
plt.title("Top 10 countries and territories by population")
plt.xlabel("Country or territory")
plt.ylabel("Population (millions)")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("graph1.png")
plt.show()

# 2. Investigate the relationship between country area and population.
# I used a scatter plot to see if larger countries tend to have larger populations.
# Different colors help distinguish the regions.

area_population = df[(df["area_kilometers"] > 0) & (df["population"] > 0)]

plt.figure(figsize=(10, 6))

for region, group in area_population.groupby("region"):
    plt.scatter(
        group["area_kilometers"],
        group["population"],
        label=region
    )

plt.xscale("log")
plt.yscale("log")
#I used logarithmic scales because some countries are much larger and more populated than others.
# Without them, smaller countries would appear crowded together, 
# making the graph difficult to read and compare.

plt.title("How does population vary with area?")
plt.xlabel("Area (km², logarithmic scale)")
plt.ylabel("Population (people, logarithmic scale)")
plt.legend(title="Region")
plt.tight_layout()
plt.savefig("graph2.png")
plt.show()





# this function counts how many countries use each language or currency

def count_places_per_value(data, column):
    pairs = data[["names_common", column]].copy()
    #create a new data frame only contaning the column we need 
    pairs[column] = pairs[column].str.split(",")
    #converting the string into a list 
    
    pairs = pairs.explode(column)
    #If a column had a list it seperates it contents to anew row keeping the other values the same  
    pairs[column] = pairs[column].str.strip()

    pairs = pairs.dropna(subset=[column])
    pairs = pairs[pairs[column] != ""]  
    pairs = pairs.drop_duplicates(subset=["names_common", column]) #subset=[] means we only want to check these column 
    # Remove missing values, empty strings, and duplicate country-value pairs

    return pairs[column].value_counts()
    #returns a Pandas Series containing each unique language or currency and how many countries and territories list it.

# 3. Most widely listed languages

language_counts = count_places_per_value(df, "languages")
top_languages = language_counts.head(10)

plt.figure(figsize=(10, 5))
plt.bar(top_languages.index, top_languages.values)
plt.title("10 language codes listed by the most countries and territories")
plt.xlabel("Language code")
plt.ylabel("Number of countries and territories")
plt.tight_layout()
#automatically adjusts the spacing in a figure to prevent titles,
# axis labels and tick labels from overlapping or being cut off.
plt.savefig("graph3.png")
plt.show()


# 4. Distribution of recorded land-neighbor counts

recorded_borders = df["borders"].dropna().str.strip()
recorded_borders = recorded_borders[recorded_borders != ""]

neighbor_counts = recorded_borders.str.split(",").str.len()

largest_count = int(neighbor_counts.max())
bin_edges = [n - 0.5 for n in range(1, largest_count + 2)]

#-0.5 beacsue we chose teh width to be 1 and we want to split on both sides of the center 
#+1 because three bars need four edges.
#Another +1 because Python's range() excludes its stopping value.
plt.figure(figsize=(10, 5))
plt.hist(neighbor_counts, bins=bin_edges)
#We chose a histogram because we want to study the frequency distribution of a numerical variable
plt.xticks(range(1, largest_count + 1))
#controls which numbers are displayed on the x-axis
plt.title("Land-neighbor counts among places with recorded borders")
plt.xlabel("Number of recorded land neighbors")
plt.ylabel("Number of countries and territories")
plt.tight_layout()
plt.savefig("graph4.png")
plt.show()


# 5. Population distribution within each region

region_names = []
region_populations = []

positive_population = df[df["population"] > 0]

for region, group in positive_population.groupby("region"):
    region_names.append(region)
    region_populations.append(group["population"])
    #We are preparing one group of population values per region
    #group is a  DataFrame containing all countries in that region, including all their columns.

plt.figure(figsize=(10, 6))
plt.boxplot(region_populations)
#we use a box plot becasue we want to compare teh distribution of population between regions 
plt.xticks(range(1, len(region_names) + 1), region_names, rotation=30, ha="right")
plt.yscale("log")
plt.title("Distribution of positive populations within each region")
plt.xlabel("Region")
plt.ylabel("Population per country or territory (people, logarithmic scale)")
plt.tight_layout()
plt.savefig("graph5.png")
plt.show()


# 6. 10  Most widely listed currencies

currency_counts = count_places_per_value(df, "currencies")
top_currencies = currency_counts.head(10)

plt.figure(figsize=(11, 6))
plt.bar(top_currencies.index, top_currencies.values)
plt.title("10 currencies listed by the most countries and territories")
plt.xlabel("Currency")
plt.ylabel("Number of countries and territories")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("graph6.png")
plt.show()

