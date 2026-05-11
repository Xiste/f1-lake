# %%

import pandas as pd
from sklearn import model_selection
from feature_engine import imputation

df = pd.read_csv("data/abt_f1_drivers_champion.csv",sep=";")
df.head()
# %%

### SEMMA

### SAMPLING
df['year'] = df['dt_ref'].apply(lambda x: x.split("-")[0])

df_driver_year = df[['driverid', 'year', 'flChampion']].drop_duplicates() 
df_driver_year.sort_values(["driverid", "year"], ascending=[True, False])

train, test = model_selection.train_test_split(
    df_driver_year,
    random_state=42,
    train_size=0.8,
    stratify=df_driver_year['flChampion'],
)

print("Taxa de Campeões Treino:", train['flChampion'].mean())
print("Taxa de Campeões Test:", test['flChampion'].mean())

df_train = train.merge(df)
df_test = test.merge(df)

print("Quantidade de linhas train:", df_train.shape)
print("Quantidade de linhas test:", df_test.shape)

features = df_train.columns[4:]
features 

x_train, y_train = df_train[features], df_train['flChampion']
x_test,  y_test = df_test[features], df_test['flChampion']


# %%

### EXPLORE

isna = x_train.isna().sum()
isna[isna > 0]
# %%

missing = imputation.ArbitraryNumberImputer(-10000)
# %%
