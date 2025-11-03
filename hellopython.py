import pandas as pd
from matplotlib import axis, pyplot as plt
import seaborn as sns

data = pd.read_csv('副本23.2采荷一幼教职工信息表(1).csv')
print(data.sample(15))

data.info()

data.describe(include='object')

for column in data[['department', 'education', 'gender', 'recruitment_channel']]:
    print(column, '-', data[column].unique())

df_model = data.rename(columns={'previous_year_rating':'last_year_rating'})

df_model.department=df_model.department.map({'Sales & Marketing':0, 'Operations':1,
                                             'Technology':2, 'Analytics':3, 'R&D':4,
                                             'Procurement':5, 'Finance':6, 'HR':7, 'Legal':8})
df_model.education=df_model.education.map({'Master & above':0, 'Bachelor':1, 'unknown':2, 'Below Secondary':3})
df_model.gender=df_model.gender.map({'f':0, 'm':1})
df_model.recruitment_channel=df_model.recruitment_channel.map({'sourcing':0, 'other':1, 'referred':2})

df_model_drop=df_model.drop(['employee_id', 'region', 'is_promoted'], axis=1)
fig=plt.figure(fisize=(15,12), dpi=6000)
ax=sns.heatmap(df_model_drop.corr(), cmap='YlGnBu', linecolor='black', lw=0.65, annot=True, alpha=.95)
plt.show()














data = pd.read_csv('employee_promotion.csv')
data.sample(15)

data.info()

data.describe(include='object')
for column in data[['department', 'education', 'gender', 'recruitment_channel']]:
    print(column, '-', data[column].unique())

df_model = data.rename(columns={'pervious_year_rating', 'last_year_rating'})
df_model.department = df_model.department.map({'Sales & Marketing':0, 'Operations':1})

df_model_drop = df_model.drop(['employee', 'region', 'is_promoted'], axis=1)





















































data = pd.read_csv('employee_promotion.csv')
data.sample(15)

data.info()

data.describe(include='object')
for column in data[['department', 'education', 'gender', 'recruitment_channel']]:
    print(column, '-', data[column].unique())

df_model = data.rename(columns={'previous_year_rating', 'last_year_rating'})
df_model.department = df_model.department.map({'Sales & Marketing':0, 'Operations':1})

df_model.dr






df_model = data.rename(columns={'previous_year_rating':'last_year_rating'})

df_model.department=df_model.department.map({'Sales & Marketing':0, 'Operations':1,
                                             'Technology':2, 'Analytics':3, 'R&D':4,
                                             'Procurement':5, 'Finance':6, 'HR':7, 'Legal':8})

df_model_drop=df_model.drop(['employee_id', 'region', 'is_promoted'], axis=1)
df_model_drop = df_model.drop(['employee_id', 'region', 'is_promoted'], axis =1)
df_model_drop = df_model.drop(['employee_id', 'region', 'is_promoted'], axis=1)















data = pd.read_csv('employee_promotion.csv')
data.sample(15)

data.info()

data.describe(include='object')
for column in data[['department', 'education', 'gender', 'recruitment_channel']]:
    print(column, '-', data[column].unique())

df_model = data.rename(columns={'previous_year_rating', 'last_year_rating'})
df_model.department = df_model.department.map({'Sales & Marketing':0, 'Operations':1})

df_model_drop = df_model.drop(['employee', 'region', 'is_promoted'], axis=1)
















data = pd.read_csv('xxxxx.csv')
data.sample(15)

data.info()
data.describe(include='object')

for column in data[['department', 'education', 'gender', 'recruitment_channel']]:
    print(column, '_', data[column].unique())

df_model=data.rename(columns={'previous_year_rating', 'last_year_rating'})
df_model.department=df_model.department.map({'Sales&Marketing':1, 'Operatons':1})
df_model_drop = df_model.drop(['employee', 'region', 'is_promoted'], axis=1)
















