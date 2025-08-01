import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

# Initialize Faker for generating random data
fake = Faker()

# Define the data generation parameters
num_rows = 10000
start_date = datetime(2007, 1, 1)
end_date = datetime(2025, 8, 1)  # Adjusted to current date
date_range = end_date - start_date

# Lists for random selection (America-based)
products = ['Plush Toys', 'Action Figures', 'Board Games', 'RC Cars', 'Dolls', 'Lego Sets', 'Puzzles', 'Model Kits',
            'Gaming Consoles', 'Drones']
regions = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 'San Antonio', 'San Diego',
           'Dallas', 'San Jose', 'Austin', 'Miami']
age_groups = ['13-17', '18-25', '26-35', '36-45', '46-60', '60+']
campaigns = ['July 4th Sale', 'Thanksgiving Deal', 'Black Friday', 'Cyber Monday', 'Summer Sale', 'Holiday Special',
             'No Campaign']
genders = ['Male', 'Female']

# Generate the data
data = []
for _ in range(num_rows):
    random_days = random.randint(0, date_range.days)
    random_date = start_date + timedelta(days=random_days)

    product = random.choice(products)
    units_sold = random.randint(1, 100)
    price = round(random.uniform(5.99, 499.99), 2)  # Price range adjusted for items like consoles
    region = random.choice(regions)
    gender = random.choice(genders)
    age_group = random.choice(age_groups)
    campaign = random.choice(campaigns)
    feedback_score = random.randint(1, 5)

    data.append([
        random_date.strftime('%Y-%m-%d'),
        product,
        units_sold,
        price,
        region,
        gender,
        age_group,
        campaign,
        feedback_score
    ])

# Create a pandas DataFrame
df = pd.DataFrame(data, columns=[
    'Date', 'Product', 'Units Sold', 'Price', 'Region',
    'Gender', 'Age Group', 'Campaign', 'Feedback Score'
])

# Save the DataFrame to an Excel file
file_path = 'sales_data_usa.xlsx'
df.to_excel(file_path, index=False)

print(f"Successfully generated an America-based Excel file with {num_rows} rows at: {file_path}")