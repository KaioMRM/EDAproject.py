import pandas as pd
import matplotlib.pyplot as plt
#import seaborn as sns

df = pd.read_csv('https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv')

plt.figure()
plt.hist(df['Age'], edgecolor='white')
plt.xlabel('Age')
plt.ylabel('Frequency')


plt.figure()
df.groupby('Sex')['Survived'].sum().plot(kind='bar')
#sns.barplot(data=df, x='Sex', y='Survived', estimator='sum')
plt.show()

group = df.groupby('Sex')['Survived']
print(f"{group.sum().to_string()}\nSobreviventes")
print(f"O total de Sobreviventes: {df['Survived'].sum()}\n")

#Parch_adults = df.loc[(df['Age'] >= 18) & (df['Parch'] >= 1), ['Name','Age', 'Parch', "SibSp"]]
#print(Parch_adults.to_string(index=False))

"""tickets_compartilhados = df['Ticket'].value_counts()
TShared = tickets_compartilhados[tickets_compartilhados > 1]
print(TShared.sum())"""

tickets_compartilhados = df['Ticket'].value_counts()
tickets_repetidos = tickets_compartilhados[tickets_compartilhados > 1].index

TShared = df.loc[df['Ticket'].isin(tickets_repetidos), ['Name', 'Ticket']]
#print(TShared.to_string(index=False))

df['Sobrenome'] = TShared['Name'].str.extract(r'^([^,]+),')
#print(df['sobrenome'].dropna().to_string(index=False))

Relative_Tickets = df.groupby(['Sobrenome', 'Ticket']).filter(lambda x: len(x) > 1 and x['Parch'].sum() > 0)
'''
Relative_Tickets[['Sobrenome', 'Ticket', 'Name', 'SibSp', 'Parch']]
      .sort_values(['Sobrenome', 'Ticket'])
      .to_string(index=False)
'''
Q_haveRelatives = Relative_Tickets['Name'].count()
Q_families = Relative_Tickets.groupby(['Sobrenome', 'Ticket']).ngroups
print(f"Haviam {Q_haveRelatives} pessoas com parentesco entre {Q_families} famílias")
