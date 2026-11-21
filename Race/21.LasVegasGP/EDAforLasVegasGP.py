import pandas as pd

File_Path = "Race/21.LasVegasGP/"

LAS = pd.read_csv(f"{File_Path}Data/LasVegasGP.csv")


print("Total rows loaded:", len(LAS))
print("Non-null count in Qualifying_Time(s):", LAS['Qualifying_Time(s)'].notnull().sum())
print("Unique values in Qualifying_Time(s):", LAS['Qualifying_Time(s)'].unique()[:10])

LAS.dropna(subset=['Qualifying_Time(s)'],inplace=True)
LAS['FP1_BestTime(s)'].fillna(LAS['FP1_BestTime(s)'].median(),inplace=True)
LAS['FP2_BestTime(s)'].fillna(LAS['FP2_BestTime(s)'].median(),inplace=True)
LAS['FP3_BestTime(s)'].fillna(LAS['FP3_BestTime(s)'].median(),inplace=True)
LAS['Sector1Time(s)'].fillna(LAS['Sector1Time(s)'].median(),inplace=True)
LAS['Sector2Time(s)'].fillna(LAS['Sector2Time(s)'].median(),inplace=True)
LAS['Sector3Time(s)'].fillna(LAS['Sector3Time(s)'].median(),inplace=True)
LAS['Average_Laptime(s)'].fillna(LAS['Average_Laptime(s)'].mean(),inplace=True)
LAS['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

LAS=LAS.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
LAS['FP1_Rank'] = LAS.index+1
LAS=LAS.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
LAS['FP2_Rank'] = LAS.index+1
LAS=LAS.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
LAS['FP3_Rank'] = LAS.index+1

LAS['FP1_DeltaToFastest'] = LAS['FP1_BestTime(s)'] - LAS['FP1_BestTime(s)'].min()
LAS['FP2_DeltaToFastest'] = LAS['FP2_BestTime(s)'] - LAS['FP2_BestTime(s)'].min()
LAS['FP3_DeltaToFastest'] = LAS['FP3_BestTime(s)'] - LAS['FP3_BestTime(s)'].min()

LAS=LAS.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
LAS['Sector1_Rank'] = LAS.index+1
LAS=LAS.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
LAS['Sector2_Rank'] = LAS.index+1
LAS=LAS.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
LAS['Sector3_Rank'] = LAS.index+1

LAS['CombinedSectorTime'] = LAS['Sector1Time(s)']+LAS['Sector2Time(s)']+LAS['Sector3Time(s)']
LAS['CombinedSectorDelta'] = LAS['CombinedSectorTime']-LAS['CombinedSectorTime'].min()

LAS=LAS.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
LAS['LapTime_Rank'] = LAS.index+1

LAS['DeltaToFastestLap'] = LAS['Average_Laptime(s)'] - LAS['Average_Laptime(s)'].min()

LAS['StartXConst'] = LAS['Starting_Pos']*LAS['ConstructorPoints']
LAS['DriXConst'] = LAS['DriverPoints']*LAS['ConstructorPoints']
LAS['FP3XStart'] = LAS['FP3_Rank']*LAS['Starting_Pos']


LAS = LAS.sort_values('Driver', ascending=True).reset_index(drop=True)

LAS.to_csv(f"{File_Path}Data/PredictionData.csv", index=False)
print("Data Loaded.")