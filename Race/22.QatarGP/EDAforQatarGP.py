import pandas as pd

File_Path = "Race/22.QatarGP/"

QAT = pd.read_csv(f"{File_Path}Data/QatarGP.csv")


print("Total rows loaded:", len(QAT))
print("Non-null count in Qualifying_Time(s):", QAT['Qualifying_Time(s)'].notnull().sum())
print("Unique values in Qualifying_Time(s):", QAT['Qualifying_Time(s)'].unique()[:10])

QAT.dropna(subset=['Qualifying_Time(s)'],inplace=True)
QAT['FP1_BestTime(s)'].fillna(QAT['FP1_BestTime(s)'].median(),inplace=True)
QAT['FP2_BestTime(s)'].fillna(QAT['FP2_BestTime(s)'].median(),inplace=True)
QAT['FP3_BestTime(s)'].fillna(QAT['FP3_BestTime(s)'].median(),inplace=True)
QAT['Sector1Time(s)'].fillna(QAT['Sector1Time(s)'].median(),inplace=True)
QAT['Sector2Time(s)'].fillna(QAT['Sector2Time(s)'].median(),inplace=True)
QAT['Sector3Time(s)'].fillna(QAT['Sector3Time(s)'].median(),inplace=True)
QAT['Average_Laptime(s)'].fillna(QAT['Average_Laptime(s)'].mean(),inplace=True)
QAT['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

QAT=QAT.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
QAT['FP1_Rank'] = QAT.index+1
QAT=QAT.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
QAT['FP2_Rank'] = QAT.index+1
QAT=QAT.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
QAT['FP3_Rank'] = QAT.index+1

QAT['FP1_DeltaToFastest'] = QAT['FP1_BestTime(s)'] - QAT['FP1_BestTime(s)'].min()
QAT['FP2_DeltaToFastest'] = QAT['FP2_BestTime(s)'] - QAT['FP2_BestTime(s)'].min()
QAT['FP3_DeltaToFastest'] = QAT['FP3_BestTime(s)'] - QAT['FP3_BestTime(s)'].min()

QAT=QAT.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
QAT['Sector1_Rank'] = QAT.index+1
QAT=QAT.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
QAT['Sector2_Rank'] = QAT.index+1
QAT=QAT.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
QAT['Sector3_Rank'] = QAT.index+1

QAT['CombinedSectorTime'] = QAT['Sector1Time(s)']+QAT['Sector2Time(s)']+QAT['Sector3Time(s)']
QAT['CombinedSectorDelta'] = QAT['CombinedSectorTime']-QAT['CombinedSectorTime'].min()

QAT=QAT.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
QAT['LapTime_Rank'] = QAT.index+1

QAT['DeltaToFastestLap'] = QAT['Average_Laptime(s)'] - QAT['Average_Laptime(s)'].min()

QAT['StartXConst'] = QAT['Starting_Pos']*QAT['ConstructorPoints']
QAT['DriXConst'] = QAT['DriverPoints']*QAT['ConstructorPoints']
QAT['FP3XStart'] = QAT['FP3_Rank']*QAT['Starting_Pos']


QAT = QAT.sort_values('Driver', ascending=True).reset_index(drop=True)

QAT.to_csv(f"{File_Path}Data/PredictionData.csv", index=False)
print("Data Loaded.")