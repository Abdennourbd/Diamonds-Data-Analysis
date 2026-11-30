import os
import pandas as pd

os.makedirs('images', exist_ok=True)

#TASK 1

with open('diamonds.csv', 'r') as f:
    df = pd.read_csv(f)

print('\nDATAFRAME HEAD:\n' , df.head(),'\n')
print('DATAFRAME SHAPE:\n' , df.shape ,'\n')
print('DATAFRAME DTYPES:\n' , df.dtypes, '\n')
print('DATAFRAME DESCRIBE:\n' , df.describe(), '\n')
print(df['cut'].value_counts(), '\n')

print('DATAFRAME DUPLICATED:\n' , df.duplicated().sum(), '\n')
print('DATAFRAME NULL VALUES:\n' , df.isnull().sum(), '\n')
print('DATAFRAME ZEROS:\n', df[df==0].count(), '\n')
print('BAD ROWS WITH ZEROS:\n', ((df['x']==0)|(df['y']==0)|(df['z']==0)).sum(), '\n')
print('see the rows wiith zeros:\n' , df[(df['x']==0)|(df['y']==0)|(df['z']==0)])
#we can see that there are 20 rows with zeros in the columns x, y, z.
# and they are all in rows where z=0.


#TASK 2

df = df.drop_duplicates()
df = df.drop(df[(df['x'] == 0) | (df['y'] == 0) | (df['z'] == 0)].index)
print('see the rows with zeros:\n' , (df[['x','y','z']]==0).sum())

print('the row with the largest y value:\n' , df.sort_values(by='y', ascending=False).head(10))
print('the row with the lowest y value:\n' , df.sort_values(by='y', ascending=True).head(10))
#we can see that the 2 crazy values are 58 and 31
y_outliers_index = df['y'].nlargest(2).index
print (y_outliers_index)
print (df.loc[y_outliers_index])

df = df.drop(y_outliers_index)
print('the row with the largest y value:\n' , df.sort_values(by='y', ascending=False).head(10), '\n')

#TASK 3
print(df.head())
# average price of diamonds by cut
print('average price of diamonds by cut:\n' , df.groupby('cut')['price'].mean(), '\n')
#average price of diamonds by cut:
#cut
#Fair         4340.677520
#Good         3916.279051
#Ideal        3462.212716
#Premium      4578.358256
#Very Good    3980.920202

# median price of diamonds by color
print('median price of diamonds by color:\n' , df.groupby('color')['price'].median(), '\n')

# average price of diamonds by clarity
print('average price of diamonds by clarity:\n' , df.groupby('clarity')['price'].mean(), '\n')

# average carat of diamonds by cut
print('average carat of diamonds by cut:\n' , df.groupby('cut')['carat'].mean(), '\n')
#average carat of diamonds by cut:
# cut
#Fair         1.043676
#Good         0.846710
#Ideal        0.703403
#Premium      0.890991
#Very Good    0.806179


# the 10 most expensive diamonds
print('the 10 most expensive diamonds:\n' , df.nlargest(10 , 'price'), '\n')

#how many diamonds have a carat greater than 2?
print('how many diamonds have a carat greater than 2?:\n' , (df['carat']>2).sum())
# 1867

# cut/color average price
print('cut/color average price:\n' , df.groupby(['cut','color'])['price'].mean().sort_values(ascending=False), '\n')
# Ideal looks cheap because Ideal diamonds are SMALLER on average
# (0.70 carat vs 1.04 for Fair), and carat is what drives price.
# The cut does not make the diamond smaller.

#TASK 4
df['price_per_carat'] = df['price'] / df['carat']
df['volume'] = df['x'] * df['y'] * df['z']

print(df['carat'].describe())
print(df['carat'].nlargest(10))
df['size_group'] = pd.cut(
    df['carat'],
    bins=[0, 0.4, 0.7, 1.04, 5.02],
    labels=['small', 'medium', 'large', 'huge']
    )
print(df.head())

print('average price of diamonds by cut:\n' , df.groupby('cut')['price_per_carat'].mean(), '\n')
print('average price of diamonds by color:\n' , df.groupby('color')['price_per_carat'].mean(), '\n')
print('average price of diamonds by clarity:\n' , df.groupby('clarity')['price_per_carat'].mean(), '\n')


#TASK 5
import matplotlib.pyplot as plt
plt.figure()
df['price'].hist(bins=50)
plt.title('Price Histogram')
plt.xlabel('Price')
plt.ylabel('Number of diamonds')
plt.savefig('images/price_histogram.png', dpi=150, bbox_inches='tight')

plt.figure()
plt.scatter(df['carat'], df['price'], alpha=0.1)
plt.title('Carat vs Price')
plt.xlabel('Carat')
plt.ylabel('Price')
plt.savefig('images/carat_vs_price.png', dpi=150, bbox_inches='tight')

#average price per cut 
plt.figure()
df.groupby('cut')['price'].mean().plot(kind='bar')
plt.title('Average Price per Cut')
plt.ylabel('Average Price')
plt.xlabel('Cut')
plt.savefig('images/avg_price_per_cut.png', dpi=150, bbox_inches='tight')

#Bar chart of average price_per_carat per clarity
plt.figure()
df.groupby('clarity')['price_per_carat'].mean().plot(kind='bar')
plt.title('Average Price per Carat per Clarity')
plt.ylabel('Average Price per Carat')
plt.xlabel('Clarity')
plt.savefig('images/price_per_carat_by_clarity.png', dpi=150, bbox_inches='tight')

corr_matrix = df.corr(numeric_only=True).round(2)
print(corr_matrix)
plt.figure()
plt.imshow(corr_matrix, cmap='coolwarm', vmin=-1, vmax=1)
plt.colorbar()
plt.xticks(range(len(corr_matrix.columns)), corr_matrix.columns, rotation=90)
plt.yticks(range(len(corr_matrix.columns)), corr_matrix.columns)
plt.title('Correlation Matrix')
plt.savefig('images/correlation_matrix.png', dpi=150, bbox_inches='tight')

# what drives diamond prices most is clearly size ( carat x volume ).
# why Ideal looks cheap: its average carat is
# the lowest (0.70), and carat-price correlation is 0.92, so smaller = cheaper.

# Why Ideal looks cheap 
order = ['Fair', 'Good', 'Very Good', 'Premium', 'Ideal']

#avg price per cut inside each size group
price_by_size = df.groupby(['size_group', 'cut'])['price'].mean().unstack()[order]
print('Average price per cut inside each size group:\n', price_by_size , '\n')

#  narrow carat band + how many rows per cut
band = df[(df['carat'] >= 0.9) & (df['carat'] <= 1.1)]
print('Narrow carat band + how many rows per cut:\n', band.groupby('cut')['price'].agg(['mean', 'count']), '\n')

#  Share of each size group inside each cut (rows sum to 100%)
share = (pd.crosstab(df['cut'], df['size_group'], normalize='index') * 100).reindex(order)
print('Share of each size group inside each cut (rows sum to 100%):\n', share, '\n')

price_by_size.plot(kind='bar')
plt.title('Average price per cut inside each size group')
plt.xlabel('Size group')
plt.ylabel('Average price')
plt.savefig('images/price_by_size_group.png', dpi=150, bbox_inches='tight')

share.plot(kind='bar', stacked=True)
plt.title('Size mix of each cut')
plt.xlabel('Cut')
plt.ylabel('% of diamonds')
plt.savefig('images/size_mix_per_cut.png', dpi=150, bbox_inches='tight')

plt.show()