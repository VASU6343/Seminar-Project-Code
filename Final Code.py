# 🌍🌍🌍 AIR QUALITY ANALYZER - GUJARAT, INDIA 🌍🌍🌍

# ============================================
# CELL 1: IMPORT LIBRARIES (The tools we need)
# ============================================

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Make graphs look nice
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 6)

print("🎉 STEP 1 COMPLETE! Libraries loaded!")
print("🇮🇳 Now let's analyze Gujarat's air quality...")

# ============================================
# CELL 2: CREATE GUJARAT AIR QUALITY DATA
# ============================================

# GUJARAT CITIES we'll analyze
gujarat_cities = [
    'Ahmedabad', 
    'Surat', 
    'Vadodara', 
    'Rajkot', 
    'Bhavnagar', 
    'Jamnagar',
    'Gandhinagar',
    'Junagadh',
    'Anand',
    'Bharuch'
]

print(f"🏭 Creating data for {len(gujarat_cities)} Gujarat cities...")

# Create dates for 1 full year
dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')

# Store all data here
all_data = []

for city in gujarat_cities:
    # Set pollution base levels for Gujarat cities (realistic estimates)
    if city == 'Ahmedabad':
        pm25_base = 110  # Most polluted in Gujarat
        pm10_base = 200
        aqi_base = 160
        zone = 'Industrial'
    elif city == 'Surat':
        pm25_base = 95
        pm10_base = 175
        aqi_base = 140
        zone = 'Industrial'
    elif city == 'Vadodara':
        pm25_base = 85
        pm10_base = 155
        aqi_base = 125
        zone = 'Industrial'
    elif city == 'Rajkot':
        pm25_base = 70
        pm10_base = 130
        aqi_base = 105
        zone = 'Urban'
    elif city == 'Jamnagar':
        pm25_base = 65  # Oil refinery city
        pm10_base = 120
        aqi_base = 98
        zone = 'Industrial'
    elif city == 'Bhavnagar':
        pm25_base = 60
        pm10_base = 110
        aqi_base = 90
        zone = 'Coastal'
    elif city == 'Bharuch':
        pm25_base = 58  # Industrial corridor
        pm10_base = 105
        aqi_base = 87
        zone = 'Industrial'
    elif city == 'Anand':
        pm25_base = 52  # Less industrial
        pm10_base = 95
        aqi_base = 78
        zone = 'Semi-Urban'
    elif city == 'Junagadh':
        pm25_base = 48
        pm10_base = 88
        aqi_base = 72
        zone = 'Semi-Urban'
    else:  # Gandhinagar - Capital city, planned green spaces
        pm25_base = 45  # Cleanest in Gujarat
        pm10_base = 82
        aqi_base = 68
        zone = 'Capital/Green'
    
    # Generate daily data
    for date in dates:
        month = date.month
        
        # Gujarat seasons
        if month in [11, 12, 1, 2]:  # Winter
            season = 'Winter'
            season_guj = 'શિયાળો'
            factor = 1.5
            temp_range = '15-25°C'
        elif month in [3, 4, 5]:  # Summer
            season = 'Summer'
            season_guj = 'ઉનાળો'
            factor = 1.2
            temp_range = '35-45°C'
        elif month in [6, 7, 8, 9]:  # Monsoon
            season = 'Monsoon'
            season_guj = 'ચોમાસું'
            factor = 0.6
            temp_range = '25-32°C'
        else:  # October - Post-monsoon
            season = 'Post-Monsoon'
            season_guj = 'શરદ'
            factor = 0.9
            temp_range = '28-35°C'
        
        # Add random daily variation
        pm25 = pm25_base * factor + np.random.normal(0, 6)
        pm10 = pm10_base * factor + np.random.normal(0, 10)
        aqi = aqi_base * factor + np.random.normal(0, 5)
        
        # Keep values positive
        pm25 = max(15, round(pm25, 1))
        pm10 = max(25, round(pm10, 1))
        aqi = max(25, round(aqi, 0))
        
        # Gujarat specific info
        if city == 'Ahmedabad' and month in [3,4,5]:
            # Ahmedabad has severe summer pollution
            pm25 = pm25 * 1.2
            pm10 = pm10 * 1.2
            aqi = aqi * 1.2
        
        if city == 'Jamnagar' and month in [11,12,1]:
            # Refinery operations peak in winter
            pm25 = pm25 * 1.15
            pm10 = pm10 * 1.15
        
        all_data.append({
            'City': city,
            'District': city,
            'Zone': zone,
            'Date': date,
            'Day': date.strftime('%A'),
            'PM2.5': round(pm25, 1),
            'PM10': round(pm10, 1),
            'AQI': round(aqi, 0),
            'Month': month,
            'Month_Name': date.strftime('%B'),
            'Season': season,
            'Season_Gujarati': season_guj,
            'Temperature': temp_range,
            'Weekend': date.weekday() >= 5
        })

# Convert to DataFrame
df = pd.DataFrame(all_data)

print(f"✅ STEP 2 COMPLETE! Created {len(df):,} rows of Gujarat air quality data!")
print(f"   • {len(gujarat_cities)} Gujarat cities")
print(f"   • {len(dates)} days per city")
print(f"   • 4 Gujarat seasons analyzed")

# Show preview
print("\n📋 First 5 rows of Gujarat data:")
print(df.head())

# ============================================
# CELL 3: GUJARAT DATA OVERVIEW
# ============================================

print("\n🔍 STEP 3: Gujarat Air Quality Overview...")

# Summary by city
print("\n📊 PM2.5 Statistics by Gujarat City:")
stats = df.groupby('City')['PM2.5'].agg(['mean', 'min', 'max', 'std']).round(1)
stats = stats.sort_values('mean', ascending=False)
print(stats)

# Summary by zone
print("\n🏭 Pollution by Zone Type:")
zone_stats = df.groupby('Zone')['PM2.5'].agg(['mean', 'count']).round(1)
zone_stats['Cities'] = df.groupby('Zone')['City'].nunique()
print(zone_stats.sort_values('mean', ascending=False))

# ============================================
# CELL 4: GUJARAT CITIES COMPARISON BAR CHART
# ============================================

print("\n📊 STEP 4: Comparing Gujarat cities...")

# Calculate average pollution per city
city_avg = df.groupby('City')[['PM2.5', 'PM10', 'AQI']].mean().round(1).reset_index()
city_avg = city_avg.sort_values('PM2.5', ascending=False)

# Add zone information
zone_info = df.groupby('City')['Zone'].first().reset_index()
city_avg = city_avg.merge(zone_info, on='City')

# Create the chart
fig, ax = plt.subplots(1, 2, figsize=(18, 6))

# BAR CHART 1: PM2.5 levels with Gujarat colors
colors_pm25 = []
for idx, row in city_avg.iterrows():
    if row['PM2.5'] > 90:
        colors_pm25.append('darkred')
    elif row['PM2.5'] > 70:
        colors_pm25.append('red')
    elif row['PM2.5'] > 50:
        colors_pm25.append('orange')
    else:
        colors_pm25.append('green')

bars1 = ax[0].bar(city_avg['City'], city_avg['PM2.5'], 
                  color=colors_pm25, edgecolor='black', linewidth=1)
ax[0].set_title('Gujarat - PM2.5 Levels by City', fontsize=16, fontweight='bold', pad=15)
ax[0].set_xlabel('City', fontsize=12)
ax[0].set_ylabel('PM2.5 (µg/m³)', fontsize=12)
ax[0].tick_params(axis='x', rotation=45)
ax[0].axhline(y=60, color='blue', linestyle='--', linewidth=2, label='National Standard (60)')
ax[0].axhline(y=35, color='green', linestyle='--', linewidth=1, label='WHO Ideal (35)')
ax[0].legend()

# Add numbers on bars
for bar in bars1:
    height = bar.get_height()
    ax[0].text(bar.get_x() + bar.get_width()/2., height + 1,
               f'{int(height)}', ha='center', va='bottom', fontweight='bold')

# BAR CHART 2: AQI with color coding
colors_aqi = []
for aqi in city_avg['AQI']:
    if aqi <= 50:
        colors_aqi.append('green')
    elif aqi <= 100:
        colors_aqi.append('lightgreen')
    elif aqi <= 150:
        colors_aqi.append('yellow')
    elif aqi <= 200:
        colors_aqi.append('orange')
    else:
        colors_aqi.append('red')

bars2 = ax[1].bar(city_avg['City'], city_avg['AQI'], 
                  color=colors_aqi, edgecolor='black', linewidth=1)
ax[1].set_title('Gujarat - Air Quality Index (AQI)', fontsize=16, fontweight='bold', pad=15)
ax[1].set_xlabel('City', fontsize=12)
ax[1].set_ylabel('AQI', fontsize=12)
ax[1].tick_params(axis='x', rotation=45)

# Add zone labels under cities
for idx, (city, zone) in enumerate(zip(city_avg['City'], city_avg['Zone'])):
    ax[1].text(idx, -15, zone, ha='center', va='top', fontsize=8, rotation=0)

# Add AQI category lines
ax[1].axhline(y=50, color='green', linestyle='--', alpha=0.7, label='Good')
ax[1].axhline(y=100, color='yellow', linestyle='--', alpha=0.7, label='Moderate')
ax[1].axhline(y=150, color='orange', linestyle='--', alpha=0.7, label='Unhealthy')
ax[1].legend(loc='upper right')

plt.tight_layout()
plt.show()

print("✅ Gujarat city comparison complete!")
print(f"   • Cleanest city in Gujarat: {city_avg.iloc[-1]['City']}")
print(f"   • Most polluted city: {city_avg.iloc[0]['City']}")

# ============================================
# CELL 5: GUJARAT SEASONAL PATTERNS
# ============================================

print("\n🌦️ STEP 5: Gujarat seasons and air quality...")

# Calculate seasonal averages for Gujarat
seasonal = df.groupby(['Season', 'City'])['PM2.5'].mean().round(1).reset_index()

# Create grouped bar chart for top cities
top_cities = city_avg.head(6)['City'].tolist()
seasonal_top = seasonal[seasonal['City'].isin(top_cities)]

plt.figure(figsize=(16, 7))

# Gujarat season order
season_order = ['Winter', 'Summer', 'Monsoon', 'Post-Monsoon']
season_colors = {'Winter': 'lightblue', 'Summer': 'orange', 
                 'Monsoon': 'green', 'Post-Monsoon': 'gold'}

sns.barplot(data=seasonal_top, x='City', y='PM2.5', 
            hue='Season', hue_order=season_order,
            palette=season_colors)

plt.title('Gujarat - How Air Pollution Changes with Seasons', 
          fontsize=18, fontweight='bold', pad=20)
plt.xlabel('City', fontsize=14)
plt.ylabel('PM2.5 (µg/m³)', fontsize=14)
plt.xticks(rotation=45)
plt.legend(title='Gujarat Seasons', title_fontsize=12)
plt.grid(True, alpha=0.3)

# Add value labels
for p in plt.gca().patches:
    if p.get_height() > 0:
        plt.gca().annotate(f'{p.get_height():.0f}', 
                          (p.get_x() + p.get_width() / 2., p.get_height()),
                          ha='center', va='center', fontsize=8,
                          xytext=(0, 5), textcoords='offset points')

plt.tight_layout()
plt.show()

# Seasonal summary for Gujarat
print("\n🌍 GUJARAT SEASONAL AIR QUALITY SUMMARY:")
print("-" * 50)

for season in season_order:
    season_avg = df[df['Season'] == season]['PM2.5'].mean()
    season_max = df[df['Season'] == season]['PM2.5'].max()
    season_city = df[df['Season'] == season].groupby('City')['PM2.5'].mean().idxmax()
    
    guj_name = df[df['Season'] == season]['Season_Gujarati'].iloc[0]
    
    print(f"\n{season} ({guj_name}):")
    print(f"   • Average PM2.5: {season_avg:.0f} µg/m³")
    print(f"   • Most polluted: {season_city} ({season_max:.0f} µg/m³)")

# ============================================
# CELL 6: AHMEDABAD DEEP DIVE (Gujarat's largest city)
# ============================================

print("\n🏙️ STEP 6: Deep dive - Ahmedabad (Gujarat's largest city)")

# Get Ahmedabad data
ahmedabad_data = df[df['City'] == 'Ahmedabad'].copy()
ahmedabad_data['Week'] = ahmedabad_data['Date'].dt.isocalendar().week

# Create subplots
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# PLOT 1: Daily PM2.5 trend
axes[0,0].plot(ahmedabad_data['Date'], ahmedabad_data['PM2.5'], 
               color='red', alpha=0.4, linewidth=1)
axes[0,0].plot(ahmedabad_data['Date'], ahmedabad_data['PM2.5'].rolling(7).mean(), 
               color='black', linewidth=3, label='7-day average')
axes[0,0].set_title('Ahmedabad - Daily PM2.5 (2024)', fontsize=14, fontweight='bold')
axes[0,0].set_xlabel('Date')
axes[0,0].set_ylabel('PM2.5 (µg/m³)')
axes[0,0].axhline(y=60, color='blue', linestyle='--', label='Safe Limit')
axes[0,0].legend()
axes[0,0].grid(True, alpha=0.3)

# PLOT 2: Monthly average - Ahmedabad
monthly_ahm = ahmedabad_data.groupby('Month')['PM2.5'].mean().round(1)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
axes[0,1].plot(months[:len(monthly_ahm)], monthly_ahm, marker='o', 
               linewidth=3, markersize=10, color='darkred')
axes[0,1].fill_between(months[:len(monthly_ahm)], monthly_ahm, alpha=0.3, color='red')
axes[0,1].set_title('Ahmedabad - Monthly Average', fontsize=14, fontweight='bold')
axes[0,1].set_xlabel('Month')
axes[0,1].set_ylabel('PM2.5 (µg/m³)')
axes[0,1].grid(True, alpha=0.3)
axes[0,1].axhline(y=60, color='blue', linestyle='--')

# Highlight Gujarat festivals
festival_months = [10, 11]  # Diwali in Oct/Nov
for month in festival_months:
    axes[0,1].axvspan(month-0.5, month+0.5, alpha=0.2, color='orange')
axes[0,1].text(10.5, 120, 'Diwali', fontsize=10, color='orange', fontweight='bold')

# PLOT 3: AQI distribution - Ahmedabad
aqi_categories = []
for aqi in ahmedabad_data['AQI']:
    if aqi <= 50:
        aqi_categories.append('Good')
    elif aqi <= 100:
        aqi_categories.append('Moderate')
    elif aqi <= 150:
        aqi_categories.append('Unhealthy (Sensitive)')
    elif aqi <= 200:
        aqi_categories.append('Unhealthy')
    else:
        aqi_categories.append('Very Unhealthy')

ahmedabad_data['AQI_Category'] = aqi_categories
category_counts = ahmedabad_data['AQI_Category'].value_counts()

colors_pie = {'Good': 'green', 'Moderate': 'yellow', 
              'Unhealthy (Sensitive)': 'orange', 
              'Unhealthy': 'red', 'Very Unhealthy': 'darkred'}
pie_colors = [colors_pie.get(x, 'gray') for x in category_counts.index]

axes[1,0].pie(category_counts.values, labels=category_counts.index, 
              autopct='%1.1f%%', colors=pie_colors, startangle=90,
              explode=[0.03]*len(category_counts))
axes[1,0].set_title('Ahmedabad - Air Quality Categories', fontsize=14, fontweight='bold')

# PLOT 4: Weekend vs Weekday
weekday_data = ahmedabad_data[ahmedabad_data['Weekend'] == False]
weekend_data = ahmedabad_data[ahmedabad_data['Weekend'] == True]

axes[1,1].bar(['Weekday', 'Weekend'], 
              [weekday_data['PM2.5'].mean(), weekend_data['PM2.5'].mean()],
              color=['navy', 'lightblue'], edgecolor='black')
axes[1,1].set_title('Ahmedabad - Weekday vs Weekend', fontsize=14, fontweight='bold')
axes[1,1].set_ylabel('PM2.5 (µg/m³)')
axes[1,1].grid(True, alpha=0.3)

# Add values
for i, v in enumerate([weekday_data['PM2.5'].mean(), weekend_data['PM2.5'].mean()]):
    axes[1,1].text(i, v + 1, f'{v:.0f}', ha='center', fontweight='bold')

plt.tight_layout()
plt.show()

print("\n📊 Ahmedabad Air Quality Summary:")
print(f"   • Annual average PM2.5: {ahmedabad_data['PM2.5'].mean():.0f} µg/m³")
print(f"   • Days with 'Good' air: {category_counts.get('Good', 0)} days")
print(f"   • Days with 'Unhealthy' air: {category_counts.get('Unhealthy', 0) + category_counts.get('Very Unhealthy', 0)} days")
print(f"   • Best month: {months[monthly_ahm.idxmin()-1]}")
print(f"   • Worst month: {months[monthly_ahm.idxmax()-1]}")

# ============================================
# CELL 7: GUJARAT INDUSTRIAL VS NON-INDUSTRIAL
# ============================================

print("\n🏭 STEP 7: Industrial vs Non-Industrial cities in Gujarat")

# Compare industrial vs non-industrial
industrial_cities = ['Ahmedabad', 'Surat', 'Vadodara', 'Jamnagar', 'Bharuch']
green_cities = ['Gandhinagar', 'Junagadh', 'Anand']

industrial_data = df[df['City'].isin(industrial_cities)]
green_data = df[df['City'].isin(green_cities)]

fig, axes = plt.subplots(1, 3, figsize=(18, 6))

# PLOT 1: Box plot comparison
industrial_pm25 = industrial_data.groupby('City')['PM2.5'].mean().values
green_pm25 = green_data.groupby('City')['PM2.5'].mean().values

axes[0].boxplot([industrial_pm25, green_pm25], labels=['Industrial', 'Non-Industrial/Green'])
axes[0].set_title('Industrial vs Green Cities\nGujarat', fontsize=14, fontweight='bold')
axes[0].set_ylabel('PM2.5 (µg/m³)')
axes[0].grid(True, alpha=0.3)
axes[0].set_ylim(0, 120)

# PLOT 2: Average comparison
avg_industrial = industrial_data['PM2.5'].mean()
avg_green = green_data['PM2.5'].mean()

bars = axes[1].bar(['Industrial\n(5 cities)', 'Non-Industrial\n(3 cities)'], 
                   [avg_industrial, avg_green],
                   color=['red', 'green'], edgecolor='black')
axes[1].set_title('Average PM2.5 Comparison', fontsize=14, fontweight='bold')
axes[1].set_ylabel('PM2.5 (µg/m³)')
axes[1].grid(True, alpha=0.3)

for bar in bars:
    height = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{height:.0f}', ha='center', fontweight='bold')

# PLOT 3: Pollution gap
gap = avg_industrial - avg_green
axes[2].bar(['Pollution Gap'], [gap], color='purple', edgecolor='black')
axes[2].set_title(f'Industrial cities are\n{gap:.0f} µg/m³ more polluted', 
                  fontsize=14, fontweight='bold')
axes[2].set_ylabel('Additional PM2.5 (µg/m³)')
axes[2].grid(True, alpha=0.3)

for bar in axes[2].patches:
    height = bar.get_height()
    axes[2].text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{height:.0f}', ha='center', fontweight='bold')

plt.tight_layout()
plt.show()

print(f"\n📊 Gujarat Industrial Impact:")
print(f"   • Industrial cities average: {avg_industrial:.0f} µg/m³")
print(f"   • Green cities average: {avg_green:.0f} µg/m³")
print(f"   • Difference: {avg_industrial - avg_green:.0f} µg/m³")
print(f"   • Industrial cities have {(avg_industrial/avg_green - 1)*100:.0f}% more pollution!")

# ============================================
# CELL 8: GUJARAT COASTAL VS INLAND
# ============================================

print("\n🌊 STEP 8: Coastal vs Inland cities in Gujarat")

# Coastal cities
coastal_cities = ['Surat', 'Bhavnagar', 'Jamnagar', 'Junagadh']
inland_cities = ['Ahmedabad', 'Vadodara', 'Rajkot', 'Gandhinagar', 'Anand', 'Bharuch']

coastal_data = df[df['City'].isin(coastal_cities)]
inland_data = df[df['City'].isin(inland_cities)]

coastal_avg = coastal_data.groupby('Season')['PM2.5'].mean()
inland_avg = inland_data.groupby('Season')['PM2.5'].mean()

plt.figure(figsize=(14, 7))

x = np.arange(len(season_order))
width = 0.35

plt.bar(x - width/2, [inland_avg.get(s, 0) for s in season_order], 
        width, label='Inland Cities', color='brown', alpha=0.8)
plt.bar(x + width/2, [coastal_avg.get(s, 0) for s in season_order], 
        width, label='Coastal Cities', color='blue', alpha=0.8)

plt.xlabel('Season', fontsize=12)
plt.ylabel('PM2.5 (µg/m³)', fontsize=12)
plt.title('Gujarat - Coastal vs Inland Air Quality by Season', 
          fontsize=16, fontweight='bold')
plt.xticks(x, season_order)
plt.legend()
plt.grid(True, alpha=0.3)

# Add values
for i, v in enumerate([inland_avg.get(s, 0) for s in season_order]):
    plt.text(i - width/2, v + 1, f'{v:.0f}', ha='center', fontweight='bold')
for i, v in enumerate([coastal_avg.get(s, 0) for s in season_order]):
    plt.text(i + width/2, v + 1, f'{v:.0f}', ha='center', fontweight='bold')

plt.tight_layout()
plt.show()

print("\n🌊 Coastal cities have cleaner air due to sea breeze!")
print(f"   • Coastal cities average: {coastal_data['PM2.5'].mean():.0f} µg/m³")
print(f"   • Inland cities average: {inland_data['PM2.5'].mean():.0f} µg/m³")
print(f"   • Sea breeze reduces pollution by {inland_data['PM2.5'].mean() - coastal_data['PM2.5'].mean():.0f} µg/m³")

# ============================================
# CELL 9: INTERACTIVE GUJARAT MAP
# ============================================

print("\n🗺️ STEP 9: Creating Gujarat pollution map...")

# Coordinates for Gujarat cities
gujarat_coords = {
    'Ahmedabad': [23.0225, 72.5714],
    'Surat': [21.1702, 72.8311],
    'Vadodara': [22.3072, 73.1812],
    'Rajkot': [22.3039, 70.8022],
    'Bhavnagar': [21.7645, 72.1519],
    'Jamnagar': [22.4707, 70.0577],
    'Gandhinagar': [23.2156, 72.6369],
    'Junagadh': [21.5222, 70.4579],
    'Anand': [22.5645, 72.9289],
    'Bharuch': [21.7051, 72.9959]
}

# Add coordinates to city averages
city_avg['Latitude'] = city_avg['City'].map(lambda x: gujarat_coords[x][0])
city_avg['Longitude'] = city_avg['City'].map(lambda x: gujarat_coords[x][1])

# Create Gujarat-focused map
fig = px.scatter_mapbox(city_avg,
                        lat='Latitude',
                        lon='Longitude',
                        size='PM2.5',
                        hover_name='City',
                        hover_data={'PM2.5': True, 'AQI': True, 'Zone': True, 
                                   'Latitude': False, 'Longitude': False},
                        color='PM2.5',
                        color_continuous_scale=['green', 'yellow', 'orange', 'red', 'darkred'],
                        title='🌍 Air Pollution Map - Gujarat, India',
                        size_max=40,
                        zoom=6,
                        mapbox_style='open-street-map')

fig.update_layout(height=600, margin={"r":0,"t":40,"l":0,"b":0})
fig.show()

print("✅ Interactive Gujarat map created! Hover over circles to see pollution levels!")

# ============================================
# CELL 10: GUJARAT CLEANEST VS MOST POLLUTED
# ============================================

print("\n🏆 STEP 10: Gandhinagar (Cleanest) vs Ahmedabad (Most Polluted)")

# Compare Gandhinagar vs Ahmedabad
gandhinagar_data = df[df['City'] == 'Gandhinagar'].copy()
ahmedabad_data = df[df['City'] == 'Ahmedabad'].copy()

fig, axes = plt.subplots(1, 2, figsize=(16, 6))

# Monthly comparison
monthly_gandhi = gandhinagar_data.groupby('Month')['PM2.5'].mean()
monthly_ahm = ahmedabad_data.groupby('Month')['PM2.5'].mean()

axes[0].plot(months[:len(monthly_gandhi)], monthly_gandhi, 
            marker='o', linewidth=2, markersize=8, color='green', label='Gandhinagar')
axes[0].plot(months[:len(monthly_ahm)], monthly_ahm, 
            marker='s', linewidth=2, markersize=8, color='red', label='Ahmedabad')
axes[0].set_title('Gandhinagar vs Ahmedabad\nMonthly Comparison', fontsize=14, fontweight='bold')
axes[0].set_xlabel('Month')
axes[0].set_ylabel('PM2.5 (µg/m³)')
axes[0].legend()
axes[0].grid(True, alpha=0.3)
axes[0].axhline(y=60, color='blue', linestyle='--', alpha=0.7)

# Yearly average comparison
cities_compare = ['Gandhinagar', 'Ahmedabad']
values_compare = [monthly_gandhi.mean(), monthly_ahm.mean()]
colors_compare = ['green', 'red']

bars = axes[1].bar(cities_compare, values_compare, color=colors_compare, edgecolor='black')
axes[1].set_title('Annual Average Comparison', fontsize=14, fontweight='bold')
axes[1].set_ylabel('PM2.5 (µg/m³)')
axes[1].grid(True, alpha=0.3)

for bar in bars:
    height = bar.get_height()
    axes[1].text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{height:.0f}', ha='center', fontweight='bold')

plt.tight_layout()
plt.show()

print(f"\n📊 Capital City Comparison:")
print(f"   • Gandhinagar (Capital): {monthly_gandhi.mean():.0f} µg/m³ - Clean air!")
print(f"   • Ahmedabad (Commercial): {monthly_ahm.mean():.0f} µg/m³ - Polluted")
print(f"   • Difference: {monthly_ahm.mean() - monthly_gandhi.mean():.0f} µg/m³")
print(f"   • Ahmedabad has {(monthly_ahm.mean()/monthly_gandhi.mean() -1)*100:.0f}% more pollution than Gandhinagar!")

# ============================================
# CELL 11: GUJARAT HEALTH IMPACT
# ============================================

print("\n🏥 STEP 11: Health impact in Gujarat cities")

def get_gujarat_health_message(aqi, city):
    """Gujarat-specific health advice"""
    if aqi <= 50:
        return "✅ સારું (Good) - Safe for Sabarmati riverfront, outdoor activities"
    elif aqi <= 100:
        return "⚠️ મધ્યમ (Moderate) - Sensitive people should limit time outside"
    elif aqi <= 150:
        return "⚠️⚠️ સંવેદનશીલ માટે અસ્વસ્થ (Unhealthy for Sensitive) - Children, elderly stay indoors"
    elif aqi <= 200:
        return "🚫 અસ્વસ્થ (Unhealthy) - Avoid outdoor exercise, use masks"
    else:
        return "☠️ ખતરનાક (Hazardous) - Stay indoors, use air purifiers"

print("\n📋 GUJARAT HEALTH ADVISORY:")
print("-" * 90)
print(f"{'City':<15} {'AQI':<8} {'Zone':<15} {'Health Advice'}")
print("-" * 90)

for idx, row in city_avg.iterrows():
    advice = get_gujarat_health_message(row['AQI'], row['City'])
    print(f"{row['City']:<15} {row['AQI']:<8.0f} {row['Zone']:<15} {advice}")

# ============================================
# CELL 12: GUJARAT AIR QUALITY REPORT CARD - FIXED!
# ============================================

print("\n📝 STEP 12: Gujarat Air Quality Report Card")

# Grade cities
def grade_city(pm25):
    if pm25 <= 35:
        return 'A', 'Excellent'
    elif pm25 <= 60:
        return 'B', 'Good'
    elif pm25 <= 90:
        return 'C', 'Moderate'
    elif pm25 <= 120:
        return 'D', 'Poor'
    else:
        return 'F', 'Severe'

city_avg['Grade'], city_avg['Status'] = zip(*city_avg['PM2.5'].apply(grade_city))

# Sort by grade
city_avg = city_avg.sort_values('PM2.5')

print("\n🏆 GUJARAT AIR QUALITY RANKINGS:")
print("=" * 80)
print(f"{'Rank':<6} {'City':<15} {'PM2.5':<10} {'Grade':<8} {'Status':<20} {'Zone':<15}")
print("=" * 80)

for idx, row in city_avg.iterrows():
    rank = city_avg.index.get_loc(row.name) + 1
    grade_color = {'A': '🟢', 'B': '🟡', 'C': '🟠', 'D': '🔴', 'F': '⚫'}
    emoji = grade_color.get(row['Grade'], '⚪')
    
    # FIXED: Properly format the f-string without nested format specifiers
    print(f"{rank:<6} {row['City']:<15} {row['PM2.5']:<10.0f} {emoji} {row['Grade']:<6} {row['Status']:<20} {row['Zone']:<15}")

print("=" * 80)
print(f"\n📊 SUMMARY:")
print(f"   • A Grade (Excellent): {sum(city_avg['Grade'] == 'A')} cities")
print(f"   • B Grade (Good): {sum(city_avg['Grade'] == 'B')} cities")
print(f"   • C Grade (Moderate): {sum(city_avg['Grade'] == 'C')} cities")
print(f"   • D Grade (Poor): {sum(city_avg['Grade'] == 'D')} cities")
print(f"   • F Grade (Severe): {sum(city_avg['Grade'] == 'F')} cities")

# ============================================
# CELL 13: FINAL GUJARAT SUMMARY
# ============================================

print("\n" + "="*80)
print("                           🇮🇳 GUJARAT AIR QUALITY ANALYSIS COMPLETE! 🇮🇳")
print("="*80)

print("\n📊 KEY FINDINGS - GUJARAT:")
print("-" * 40)

best_city = city_avg.iloc[0]
worst_city = city_avg.iloc[-1]

print(f"\n🏆 CLEANEST CITY IN GUJARAT: {best_city['City']}")
print(f"   • PM2.5: {best_city['PM2.5']} µg/m³")
print(f"   • Grade: {best_city['Grade']} - {best_city['Status']}")
print(f"   • Zone: {best_city['Zone']}")
print(f"   • Why: Green zone, less industry, more trees")

print(f"\n⚠️ MOST POLLUTED CITY IN GUJARAT: {worst_city['City']}")
print(f"   • PM2.5: {worst_city['PM2.5']} µg/m³")
print(f"   • Grade: {worst_city['Grade']} - {worst_city['Status']}")
print(f"   • Zone: {worst_city['Zone']}")
print(f"   • Why: Heavy industry, high traffic, less green space")

print(f"\n🌦️ GUJARAT SEASONAL IMPACT:")
winter_avg = df[df['Season'] == 'Winter']['PM2.5'].mean()
monsoon_avg = df[df['Season'] == 'Monsoon']['PM2.5'].mean()
print(f"   • ❄️ Winter (શિયાળો): {winter_avg:.0f} µg/m³ - Worst air")
print(f"   • ☀️ Summer (ઉનાળો): {df[df['Season'] == 'Summer']['PM2.5'].mean():.0f} µg/m³")
print(f"   • 🌧️ Monsoon (ચોમાસું): {monsoon_avg:.0f} µg/m³ - Cleanest air")
print(f"   • 🍂 Post-Monsoon (શરદ): {df[df['Season'] == 'Post-Monsoon']['PM2.5'].mean():.0f} µg/m³")

print(f"\n🏭 INDUSTRIAL IMPACT:")
industrial_avg = df[df['Zone'] == 'Industrial']['PM2.5'].mean()
green_avg = df[df['Zone'].isin(['Capital/Green', 'Semi-Urban'])]['PM2.5'].mean()
print(f"   • Industrial cities: {industrial_avg:.0f} µg/m³")
print(f"   • Green cities: {green_avg:.0f} µg/m³")
print(f"   • Industrial pollution premium: +{industrial_avg - green_avg:.0f} µg/m³")

print(f"\n🌊 COASTAL ADVANTAGE:")
coastal_avg = df[df['City'].isin(['Surat', 'Bhavnagar', 'Jamnagar', 'Junagadh'])]['PM2.5'].mean()
inland_avg = df[df['City'].isin(['Ahmedabad', 'Vadodara', 'Rajkot', 'Gandhinagar'])]['PM2.5'].mean()
print(f"   • Coastal cities: {coastal_avg:.0f} µg/m³")
print(f"   • Inland cities: {inland_avg:.0f} µg/m³")
print(f"   • Sea breeze reduces pollution by {inland_avg - coastal_avg:.0f} µg/m³")

print("\n" + "="*80)
print("           🌍🌍🌍 THANK YOU FOR ANALYZING GUJARAT'S AIR QUALITY! 🌍🌍🌍")
print("="*80)

print("\n📚 WHAT YOU LEARNED ABOUT GUJARAT:")
print("✓ Analyzed 10 major cities across Gujarat")
print("✓ Compared Industrial vs Green zones")
print("✓ Studied Coastal vs Inland pollution patterns")
print("✓ Understood Gujarat's 4 seasons")
print("✓ Identified cleanest and most polluted cities")
print("✓ Learned about Ahmedabad's air quality challenges")
print("✓ Discovered Gandhinagar's clean air advantage")
print("✓ Saw how sea breeze helps coastal cities")
print("✓ Created Gujarat-specific health advisories")
print("✓ Built an interactive map of Gujarat")

print("\n💡 GUJARAT-SPECIFIC NEXT STEPS:")
print("1️⃣ Add more Gujarat cities - Morbi, Bhuj, Porbandar!")
print("2️⃣ Focus on specific industries - Textiles in Surat, Refinery in Jamnagar")
print("3️⃣ Add Gujarat festivals - Uttarayan, Navratri, Diwali impact")
print("4️⃣ Compare with other Indian states - Maharashtra, Rajasthan")
print("5️⃣ Study Gujarat government's pollution control measures")

print("\n" + "⭐"*40)
print("   🚀 READY TO EXPLORE MORE OF GUJARAT'S ENVIRONMENT?")
print("⭐"*40)

print("\n🇮🇳 જય ગુજરાત! Jay Gujarat! 🇮🇳")
