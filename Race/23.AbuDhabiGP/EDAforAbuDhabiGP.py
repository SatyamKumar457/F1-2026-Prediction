import pandas as pd

File_Path = "Race/23.AbuDhabiGP/"      # Change the File path

ABU = pd.read_csv(f"{File_Path}Data/AbuDhabiGP.csv")   #Change the Race name


print("Total rows loaded:", len(ABU))
print("Non-null count in Qualifying_Time(s):", ABU['Qualifying_Time(s)'].notnull().sum())
print("Unique values in Qualifying_Time(s):", ABU['Qualifying_Time(s)'].unique()[:10])

ABU.dropna(subset=['Qualifying_Time(s)'],inplace=True)
ABU['FP1_BestTime(s)'].fillna(ABU['FP1_BestTime(s)'].median(),inplace=True)
ABU['FP2_BestTime(s)'].fillna(ABU['FP2_BestTime(s)'].median(),inplace=True)
ABU['FP3_BestTime(s)'].fillna(ABU['FP3_BestTime(s)'].median(),inplace=True)
ABU['Sector1Time(s)'].fillna(ABU['Sector1Time(s)'].median(),inplace=True)
ABU['Sector2Time(s)'].fillna(ABU['Sector2Time(s)'].median(),inplace=True)
ABU['Sector3Time(s)'].fillna(ABU['Sector3Time(s)'].median(),inplace=True)
ABU['Average_Laptime(s)'].fillna(ABU['Average_Laptime(s)'].mean(),inplace=True)
ABU['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

ABU=ABU.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
ABU['FP1_Rank'] = ABU.index+1
ABU=ABU.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
ABU['FP2_Rank'] = ABU.index+1
ABU=ABU.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
ABU['FP3_Rank'] = ABU.index+1

ABU['FP1_DeltaToFastest'] = ABU['FP1_BestTime(s)'] - ABU['FP1_BestTime(s)'].min()
ABU['FP2_DeltaToFastest'] = ABU['FP2_BestTime(s)'] - ABU['FP2_BestTime(s)'].min()
ABU['FP3_DeltaToFastest'] = ABU['FP3_BestTime(s)'] - ABU['FP3_BestTime(s)'].min()

ABU=ABU.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
ABU['Sector1_Rank'] = ABU.index+1
ABU=ABU.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
ABU['Sector2_Rank'] = ABU.index+1
ABU=ABU.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
ABU['Sector3_Rank'] = ABU.index+1

ABU['CombinedSectorTime'] = ABU['Sector1Time(s)']+ABU['Sector2Time(s)']+ABU['Sector3Time(s)']
ABU['CombinedSectorDelta'] = ABU['CombinedSectorTime']-ABU['CombinedSectorTime'].min()

ABU=ABU.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
ABU['LapTime_Rank'] = ABU.index+1

ABU['DeltaToFastestLap'] = ABU['Average_Laptime(s)'] - ABU['Average_Laptime(s)'].min()

ABU['StartXConst'] = ABU['Starting_Pos']*ABU['ConstructorPoints']
ABU['DriXConst'] = ABU['DriverPoints']*ABU['ConstructorPoints']
ABU['FP3XStart'] = ABU['FP3_Rank']*ABU['Starting_Pos']


ABU = ABU.sort_values('Driver', ascending=True).reset_index(drop=True)

ABU.to_csv(f"{File_Path}Data/PredictionData.csv", index=False)
print("Data Loaded.")