import numpy as np
import pandas as pd


print('\n1. ----------------------')


# Refer: https://drive.google.com/file/d/1qT5ec-whgtw0Rl3uuX225bhN7nSMKZFl/view?usp=sharing
# Series in panda.
arr = np.array(['Apple', 'Banana', 'Orange'])
s = pd.Series(arr)
print(s)
print(s.index)
print(s.shape)
print(s.dtype)
print(s.size)
print(s.empty)
print(s.hasnans)
print(s.nbytes)
print(s.ndim)


print('\n2. ----------------------')


# Refer: https://drive.google.com/file/d/1HXRn1IuvrPYF8QdEmQHR-4PCezuGL4tV/view?usp=sharing
# DataFrame in panda.
dict1 = {
    'name': ['Rohan', 'Raju', 'Meet', 'Geet'],
    'marks': [90, 85, 87, 91],
    'city': ['Bangalore', 'Ahmedabad', 'Surat', 'Mumbai'],
}

df = pd.DataFrame(dict1)
print(df)
print(type(df))

df.to_csv('students.csv')  # Export dataframe to csv.
# df.to_csv('students.csv', index=False)
print()

# Read from csv file.
tweets = pd.read_csv('tweets.csv')
print(tweets)
print()

print(df.head(2))  # Shows first 2 rows of dataframe
print(df.tail(2))  # Shows last 2 rows of dataframe
print()

# .describe() is used to generate summary statistics of a dataframe.
print(df.describe())
print()

# .dtypes returns the data type of each column in dataframe.
print(df.dtypes)
print()

# .index returns the index of a dataframe.
print(df.index)
print()

# .columns returns the column labels of a dataframe.
print(df.columns)
print()

# .T means transpose. It swaps rows and columns in a dataframe.
print(df.T)
print()

# Sort index in descending order.
print(df.sort_index(axis=0, ascending=False))
# print(df.sort_index(axis=1, ascending=False))
print()

# Change index of dataframe.
df.index = ['first', 'second', 'third', 'fourth']
print(df)
print()

# Change values in dataframe.
# tweets['text'][0] = 'The cat is on the roof.'  # Bad way
# tweets[0][0] = 99                              # Bad way
tweets.loc[0, 'text'] = 'This sentence is changed.'  # tweets.loc[row, column]
print(tweets.head(3))
print()

df = pd.DataFrame(np.random.rand(334, 5), index=np.arange(334))
print(df)
