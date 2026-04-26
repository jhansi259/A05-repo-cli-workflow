"""
Original prototype script (command-line version).
The full web application is in app.py.
Run with: python main.py
"""
import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Assignment': ['Math HW', 'CS Project', 'English Essay', 'Physics Lab'],
    'Days_Left': [1, 3, 5, 2]
}

df = pd.DataFrame(data)

def get_priority(days):
    if days <= 1:
        return 'High'
    elif days <= 3:
        return 'Medium'
    else:
        return 'Low'

df['Priority'] = df['Days_Left'].apply(get_priority)

print("Today's Study Plan:\n")
for index, row in df.iterrows():
    print(f"{row['Assignment']} - {row['Priority']} Priority (Due in {row['Days_Left']} days)")

priority_counts = df['Priority'].value_counts()
plt.figure()
priority_counts.plot(kind='bar')
plt.title("Assignment Priority Distribution")
plt.xlabel("Priority Level")
plt.ylabel("Number of Assignments")
plt.show()

plt.figure()
plt.bar(df['Assignment'], df['Days_Left'])
plt.title("Days Left for Each Assignment")
plt.xlabel("Assignments")
plt.ylabel("Days Remaining")
plt.xticks(rotation=30)
plt.show()
