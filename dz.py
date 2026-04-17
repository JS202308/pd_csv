import numpy as np 
import pandas as pd 
from datetime import timedelta
import matplotlib.pyplot as plt



# data = {
#     'Product': ['Laptop', 'Smartphone', 'Tablet'],
#     'Price': [1200, 800, 400],
#     'Stock': [50, 150, 200]
# }
# df = pd.DataFrame(data)

# new_data = pd.DataFrame([{'Product': 'USB Hub', 'Price': 40, 'Stock': 150, 'Warranty': '2 years'}])

# df = pd.concat([df, new_data], ignore_index=True)
# print(df)

#завдання два

data = {
    'Product': ['Laptop', 'Smartphone', 'Tablet'],
    'Price': [1200, 800, 400],
    'Stock': [50, 150, 200]
}
df = pd.DataFrame(data)

new_data = pd.DataFrame([{'Product': 'USB Hub', 'Price': 'Forty', 'Stock': 150}])
df = pd.concat([df, new_data], ignore_index=True)
print(df)
# спочатку стовпець прайс мав int64 але при додаванні рядка forty воно перевело цілий стовпець в object що тепер там можуть бути цифри і слова

df = pd.read_csv('customer_feedback.csv')
agg = (df.groupby(['Region', 'Month'])['Rating']
    .agg(
        Mean_Rating='mean',
        Max_Rating='max',
        Min_Rating='min',
        Count='count'
).reset_index())
print(agg)