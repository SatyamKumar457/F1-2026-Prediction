import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

File_Path = "Race/23.AbuDhabiGP/"  # Update the File path

AUS = pd.read_csv(f'{File_Path}Data/AustraliaGP.csv')
CHI = pd.read_csv(f'{File_Path}Data/ChinaGP.csv')
JAP = pd.read_csv(f'{File_Path}Data/JapanGP.csv')
MIA  = pd.read_csv(f'{File_Path}Data/MiamiGP.csv')
CAN = pd.read_csv(f'{File_Path}Data/CanadaGP.csv')
MON = pd.read_csv(f'{File_Path}Data/MonacoGP.csv')
BAR = pd.read_csv(f'{File_Path}Data/BarcelonaGP.csv')
AUA = pd.read_csv(f'{File_Path}Data/AustriaGP.csv')
BRI = pd.read_csv(f"{File_Path}Data/BritishGP.csv")
BEL = pd.read_csv(f"{File_Path}Data/BelgianGP.csv")
HUN = pd.read_csv(f"{File_Path}Data/HungarianGP.csv")
NED = pd.read_csv(f"{File_Path}Data/NetherlandsGP.csv")
ITL = pd.read_csv(f"{File_Path}Data/ItalyGP.csv")
SPA = pd.read_csv(f"{File_Path}Data/SpainGP.csv")
AZE = pd.read_csv(f"{File_Path}Data/AzerbaijanGP.csv")
BAH = pd.read_csv(f"{File_Path}Data/BahrainGP.csv")
SIN = pd.read_csv(f"{File_Path}Data/SingaporeGP.csv")
USA = pd.read_csv(f"{File_Path}Data/UnitedStatesGP.csv")
MEX = pd.read_csv(f"{File_Path}Data/MexicoGP.csv")
BRA = pd.read_csv(f"{File_Path}Data/BrazilGP.csv")
LAS = pd.read_csv(f"{File_Path}Data/LasVegasGP.csv")
QAT = pd.read_csv(f"{File_Path}Data/QatarGP.csv")
# Prev race csv



TRA = pd.concat([AUS,CHI,JAP,MIA,CAN,MON,BAR,AUA,BRI,BEL,HUN,NED,ITL,SPA,AZE,BAH,SIN,USA,MEX,BRA,LAS,QAT],axis=0)   # Add the race initals

TRA.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
TRA['FP1_BestTime(s)'].fillna(TRA['FP1_BestTime(s)'].median(),inplace=True)
TRA['FP2_BestTime(s)'].fillna(TRA['FP2_BestTime(s)'].median(),inplace=True)
TRA['FP3_BestTime(s)'].fillna(TRA['FP3_BestTime(s)'].median(),inplace=True)
TRA['Sector1Time(s)'].fillna(TRA['Sector1Time(s)'].median(),inplace=True)
TRA['Sector2Time(s)'].fillna(TRA['Sector2Time(s)'].median(),inplace=True)
TRA['Sector3Time(s)'].fillna(TRA['Sector3Time(s)'].median(),inplace=True)
TRA['Average_Laptime(s)'].fillna(TRA['Average_Laptime(s)'].mean(),inplace=True)
TRA['AveragePointsFromLast3Races'].fillna(0,inplace=True)


plt.figure(figsize=(10,8))
sns.heatmap(TRA.iloc[:,2:].corr(method='spearman'), cmap='turbo')

plt.title('Correlation Between Features (Spearman)', fontsize=22, fontweight='bold',pad=20)
plt.savefig(f'{File_Path}/Plots/Correlation_Heatmap.png', dpi=300, bbox_inches='tight')


corr = TRA.iloc[:,2:].corr(method='spearman')[['Race_Result']]
plt.figure(figsize=(10,8))
plt.title('Correlation of Features with Race Result (Spearman)', fontsize=22, fontweight='bold',pad=20)
sns.heatmap(corr, annot=True, cmap='turbo')
plt.savefig(f'{File_Path}/Plots/Feature_RaceResult_Correlation.png', dpi=300, bbox_inches='tight')




AUS.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
AUS['FP1_BestTime(s)'].fillna(AUS['FP1_BestTime(s)'].median(),inplace=True)
AUS['FP2_BestTime(s)'].fillna(AUS['FP2_BestTime(s)'].median(),inplace=True)
AUS['FP3_BestTime(s)'].fillna(AUS['FP3_BestTime(s)'].median(),inplace=True)
AUS['Sector1Time(s)'].fillna(AUS['Sector1Time(s)'].median(),inplace=True)
AUS['Sector2Time(s)'].fillna(AUS['Sector2Time(s)'].median(),inplace=True)
AUS['Sector3Time(s)'].fillna(AUS['Sector3Time(s)'].median(),inplace=True)
AUS['Average_Laptime(s)'].fillna(AUS['Average_Laptime(s)'].mean(),inplace=True)
AUS['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

AUS=AUS.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
AUS['FP1_Rank'] = AUS.index+1
AUS=AUS.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
AUS['FP2_Rank'] = AUS.index+1
AUS=AUS.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
AUS['FP3_Rank'] = AUS.index+1

AUS['FP1_DeltaToFastest'] = AUS['FP1_BestTime(s)'] - AUS['FP1_BestTime(s)'].min()
AUS['FP2_DeltaToFastest'] = AUS['FP2_BestTime(s)'] - AUS['FP2_BestTime(s)'].min()
AUS['FP3_DeltaToFastest'] = AUS['FP3_BestTime(s)'] - AUS['FP3_BestTime(s)'].min()

AUS=AUS.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
AUS['Sector1_Rank'] = AUS.index+1
AUS=AUS.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
AUS['Sector2_Rank'] = AUS.index+1
AUS=AUS.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
AUS['Sector3_Rank'] = AUS.index+1

AUS['CombinedSectorTime'] = AUS['Sector1Time(s)']+AUS['Sector2Time(s)']+AUS['Sector3Time(s)']
AUS['CombinedSectorDelta'] = AUS['CombinedSectorTime']-AUS['CombinedSectorTime'].min()

AUS=AUS.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
AUS['LapTime_Rank'] = AUS.index+1

AUS['DeltaToFastestLap'] = AUS['Average_Laptime(s)'] - AUS['Average_Laptime(s)'].min()

AUS['StartXConst'] = AUS['Starting_Pos']*AUS['ConstructorPoints']
AUS['DriXConst'] = AUS['DriverPoints']*AUS['ConstructorPoints']
AUS['FP3XStart'] = AUS['FP3_Rank']*AUS['Starting_Pos']


AUS = AUS.sort_values('Driver', ascending=True).reset_index(drop=True)


CHI.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
CHI['FP1_BestTime(s)'].fillna(CHI['FP1_BestTime(s)'].median(),inplace=True)
CHI['FP2_BestTime(s)'].fillna(CHI['FP2_BestTime(s)'].median(),inplace=True)
CHI['FP3_BestTime(s)'].fillna(CHI['FP3_BestTime(s)'].median(),inplace=True)
CHI['Sector1Time(s)'].fillna(CHI['Sector1Time(s)'].median(),inplace=True)
CHI['Sector2Time(s)'].fillna(CHI['Sector2Time(s)'].median(),inplace=True)
CHI['Sector3Time(s)'].fillna(CHI['Sector3Time(s)'].median(),inplace=True)
CHI['Average_Laptime(s)'].fillna(CHI['Average_Laptime(s)'].mean(),inplace=True)
CHI['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

CHI=CHI.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
CHI['FP1_Rank'] = CHI.index+1
CHI=CHI.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
CHI['FP2_Rank'] = CHI.index+1
CHI=CHI.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
CHI['FP3_Rank'] = CHI.index+1

CHI['FP1_DeltaToFastest'] = CHI['FP1_BestTime(s)'] - CHI['FP1_BestTime(s)'].min()
CHI['FP2_DeltaToFastest'] = CHI['FP2_BestTime(s)'] - CHI['FP2_BestTime(s)'].min()
CHI['FP3_DeltaToFastest'] = CHI['FP3_BestTime(s)'] - CHI['FP3_BestTime(s)'].min()

CHI=CHI.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
CHI['Sector1_Rank'] = CHI.index+1
CHI=CHI.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
CHI['Sector2_Rank'] = CHI.index+1
CHI=CHI.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
CHI['Sector3_Rank'] = CHI.index+1

CHI['CombinedSectorTime'] = CHI['Sector1Time(s)']+CHI['Sector2Time(s)']+CHI['Sector3Time(s)']
CHI['CombinedSectorDelta'] = CHI['CombinedSectorTime']-CHI['CombinedSectorTime'].min()

CHI=CHI.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
CHI['LapTime_Rank'] = CHI.index+1

CHI['DeltaToFastestLap'] = CHI['Average_Laptime(s)'] - CHI['Average_Laptime(s)'].min()

CHI['StartXConst'] = CHI['Starting_Pos']*CHI['ConstructorPoints']
CHI['DriXConst'] = CHI['DriverPoints']*CHI['ConstructorPoints']
CHI['FP3XStart'] = CHI['FP3_Rank']*CHI['Starting_Pos']


CHI = CHI.sort_values('Driver', ascending=True).reset_index(drop=True)


JAP.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
JAP['FP1_BestTime(s)'].fillna(JAP['FP1_BestTime(s)'].median(),inplace=True)
JAP['FP2_BestTime(s)'].fillna(JAP['FP2_BestTime(s)'].median(),inplace=True)
JAP['FP3_BestTime(s)'].fillna(JAP['FP3_BestTime(s)'].median(),inplace=True)
JAP['Sector1Time(s)'].fillna(JAP['Sector1Time(s)'].median(),inplace=True)
JAP['Sector2Time(s)'].fillna(JAP['Sector2Time(s)'].median(),inplace=True)
JAP['Sector3Time(s)'].fillna(JAP['Sector3Time(s)'].median(),inplace=True)
JAP['Average_Laptime(s)'].fillna(JAP['Average_Laptime(s)'].mean(),inplace=True)
JAP['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

JAP=JAP.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
JAP['FP1_Rank'] = JAP.index+1
JAP=JAP.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
JAP['FP2_Rank'] = JAP.index+1
JAP=JAP.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
JAP['FP3_Rank'] = JAP.index+1

JAP['FP1_DeltaToFastest'] = JAP['FP1_BestTime(s)'] - JAP['FP1_BestTime(s)'].min()
JAP['FP2_DeltaToFastest'] = JAP['FP2_BestTime(s)'] - JAP['FP2_BestTime(s)'].min()
JAP['FP3_DeltaToFastest'] = JAP['FP3_BestTime(s)'] - JAP['FP3_BestTime(s)'].min()

JAP=JAP.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
JAP['Sector1_Rank'] = JAP.index+1
JAP=JAP.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
JAP['Sector2_Rank'] = JAP.index+1
JAP=JAP.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
JAP['Sector3_Rank'] = JAP.index+1

JAP['CombinedSectorTime'] = JAP['Sector1Time(s)']+JAP['Sector2Time(s)']+JAP['Sector3Time(s)']
JAP['CombinedSectorDelta'] = JAP['CombinedSectorTime']-JAP['CombinedSectorTime'].min()

JAP=JAP.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
JAP['LapTime_Rank'] = JAP.index+1

JAP['DeltaToFastestLap'] = JAP['Average_Laptime(s)'] - JAP['Average_Laptime(s)'].min()

JAP['StartXConst'] = JAP['Starting_Pos']*JAP['ConstructorPoints']
JAP['DriXConst'] = JAP['DriverPoints']*JAP['ConstructorPoints']
JAP['FP3XStart'] = JAP['FP3_Rank']*JAP['Starting_Pos']


JAP = JAP.sort_values('Driver', ascending=True).reset_index(drop=True)



MIA.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
MIA['FP1_BestTime(s)'].fillna(MIA['FP1_BestTime(s)'].median(),inplace=True)
MIA['FP2_BestTime(s)'].fillna(MIA['FP2_BestTime(s)'].median(),inplace=True)
MIA['FP3_BestTime(s)'].fillna(MIA['FP3_BestTime(s)'].median(),inplace=True)
MIA['Sector1Time(s)'].fillna(MIA['Sector1Time(s)'].median(),inplace=True)
MIA['Sector2Time(s)'].fillna(MIA['Sector2Time(s)'].median(),inplace=True)
MIA['Sector3Time(s)'].fillna(MIA['Sector3Time(s)'].median(),inplace=True)
MIA['Average_Laptime(s)'].fillna(MIA['Average_Laptime(s)'].mean(),inplace=True)
MIA['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

MIA=MIA.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
MIA['FP1_Rank'] = MIA.index+1
MIA=MIA.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
MIA['FP2_Rank'] = MIA.index+1
MIA=MIA.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
MIA['FP3_Rank'] = MIA.index+1

MIA['FP1_DeltaToFastest'] = MIA['FP1_BestTime(s)'] - MIA['FP1_BestTime(s)'].min()
MIA['FP2_DeltaToFastest'] = MIA['FP2_BestTime(s)'] - MIA['FP2_BestTime(s)'].min()
MIA['FP3_DeltaToFastest'] = MIA['FP3_BestTime(s)'] - MIA['FP3_BestTime(s)'].min()

MIA=MIA.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
MIA['Sector1_Rank'] = MIA.index+1
MIA=MIA.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
MIA['Sector2_Rank'] = MIA.index+1
MIA=MIA.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
MIA['Sector3_Rank'] = MIA.index+1

MIA['CombinedSectorTime'] = MIA['Sector1Time(s)']+MIA['Sector2Time(s)']+MIA['Sector3Time(s)']
MIA['CombinedSectorDelta'] = MIA['CombinedSectorTime']-MIA['CombinedSectorTime'].min()

MIA=MIA.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
MIA['LapTime_Rank'] = MIA.index+1

MIA['DeltaToFastestLap'] = MIA['Average_Laptime(s)'] - MIA['Average_Laptime(s)'].min()

MIA['StartXConst'] = MIA['Starting_Pos']*MIA['ConstructorPoints']
MIA['DriXConst'] = MIA['DriverPoints']*MIA['ConstructorPoints']
MIA['FP3XStart'] = MIA['FP3_Rank']*MIA['Starting_Pos']


MIA = MIA.sort_values('Driver', ascending=True).reset_index(drop=True)



CAN.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
CAN['FP1_BestTime(s)'].fillna(CAN['FP1_BestTime(s)'].median(),inplace=True)
CAN['FP2_BestTime(s)'].fillna(CAN['FP2_BestTime(s)'].median(),inplace=True)
CAN['FP3_BestTime(s)'].fillna(CAN['FP3_BestTime(s)'].median(),inplace=True)
CAN['Sector1Time(s)'].fillna(CAN['Sector1Time(s)'].median(),inplace=True)
CAN['Sector2Time(s)'].fillna(CAN['Sector2Time(s)'].median(),inplace=True)
CAN['Sector3Time(s)'].fillna(CAN['Sector3Time(s)'].median(),inplace=True)
CAN['Average_Laptime(s)'].fillna(CAN['Average_Laptime(s)'].mean(),inplace=True)
CAN['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

CAN=CAN.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
CAN['FP1_Rank'] = CAN.index+1
CAN=CAN.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
CAN['FP2_Rank'] = CAN.index+1
CAN=CAN.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
CAN['FP3_Rank'] = CAN.index+1

CAN['FP1_DeltaToFastest'] = CAN['FP1_BestTime(s)'] - CAN['FP1_BestTime(s)'].min()
CAN['FP2_DeltaToFastest'] = CAN['FP2_BestTime(s)'] - CAN['FP2_BestTime(s)'].min()
CAN['FP3_DeltaToFastest'] = CAN['FP3_BestTime(s)'] - CAN['FP3_BestTime(s)'].min()

CAN=CAN.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
CAN['Sector1_Rank'] = CAN.index+1
CAN=CAN.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
CAN['Sector2_Rank'] = CAN.index+1
CAN=CAN.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
CAN['Sector3_Rank'] = CAN.index+1

CAN['CombinedSectorTime'] = CAN['Sector1Time(s)']+CAN['Sector2Time(s)']+CAN['Sector3Time(s)']
CAN['CombinedSectorDelta'] = CAN['CombinedSectorTime']-CAN['CombinedSectorTime'].min()

CAN=CAN.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
CAN['LapTime_Rank'] = CAN.index+1

CAN['DeltaToFastestLap'] = CAN['Average_Laptime(s)'] - CAN['Average_Laptime(s)'].min()

CAN['StartXConst'] = CAN['Starting_Pos']*CAN['ConstructorPoints']
CAN['DriXConst'] = CAN['DriverPoints']*CAN['ConstructorPoints']
CAN['FP3XStart'] = CAN['FP3_Rank']*CAN['Starting_Pos']


CAN = CAN.sort_values('Driver', ascending=True).reset_index(drop=True)



MON.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
MON['FP1_BestTime(s)'].fillna(MON['FP1_BestTime(s)'].median(),inplace=True)
MON['FP2_BestTime(s)'].fillna(MON['FP2_BestTime(s)'].median(),inplace=True)
MON['FP3_BestTime(s)'].fillna(MON['FP3_BestTime(s)'].median(),inplace=True)
MON['Sector1Time(s)'].fillna(MON['Sector1Time(s)'].median(),inplace=True)
MON['Sector2Time(s)'].fillna(MON['Sector2Time(s)'].median(),inplace=True)
MON['Sector3Time(s)'].fillna(MON['Sector3Time(s)'].median(),inplace=True)
MON['Average_Laptime(s)'].fillna(MON['Average_Laptime(s)'].mean(),inplace=True)
MON['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

MON=MON.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
MON['FP1_Rank'] = MON.index+1
MON=MON.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
MON['FP2_Rank'] = MON.index+1
MON=MON.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
MON['FP3_Rank'] = MON.index+1

MON['FP1_DeltaToFastest'] = MON['FP1_BestTime(s)'] - MON['FP1_BestTime(s)'].min()
MON['FP2_DeltaToFastest'] = MON['FP2_BestTime(s)'] - MON['FP2_BestTime(s)'].min()
MON['FP3_DeltaToFastest'] = MON['FP3_BestTime(s)'] - MON['FP3_BestTime(s)'].min()

MON=MON.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
MON['Sector1_Rank'] = MON.index+1
MON=MON.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
MON['Sector2_Rank'] = MON.index+1
MON=MON.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
MON['Sector3_Rank'] = MON.index+1

MON['CombinedSectorTime'] = MON['Sector1Time(s)']+MON['Sector2Time(s)']+MON['Sector3Time(s)']
MON['CombinedSectorDelta'] = MON['CombinedSectorTime']-MON['CombinedSectorTime'].min()

MON=MON.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
MON['LapTime_Rank'] = MON.index+1

MON['DeltaToFastestLap'] = MON['Average_Laptime(s)'] - MON['Average_Laptime(s)'].min()

MON['StartXConst'] = MON['Starting_Pos']*MON['ConstructorPoints']
MON['DriXConst'] = MON['DriverPoints']*MON['ConstructorPoints']
MON['FP3XStart'] = MON['FP3_Rank']*MON['Starting_Pos']


MON = MON.sort_values('Driver', ascending=True).reset_index(drop=True)



BAR.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
BAR['FP1_BestTime(s)'].fillna(BAR['FP1_BestTime(s)'].median(),inplace=True)
BAR['FP2_BestTime(s)'].fillna(BAR['FP2_BestTime(s)'].median(),inplace=True)
BAR['FP3_BestTime(s)'].fillna(BAR['FP3_BestTime(s)'].median(),inplace=True)
BAR['Sector1Time(s)'].fillna(BAR['Sector1Time(s)'].median(),inplace=True)
BAR['Sector2Time(s)'].fillna(BAR['Sector2Time(s)'].median(),inplace=True)
BAR['Sector3Time(s)'].fillna(BAR['Sector3Time(s)'].median(),inplace=True)
BAR['Average_Laptime(s)'].fillna(BAR['Average_Laptime(s)'].mean(),inplace=True)
BAR['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

BAR=BAR.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
BAR['FP1_Rank'] = BAR.index+1
BAR=BAR.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
BAR['FP2_Rank'] = BAR.index+1
BAR=BAR.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
BAR['FP3_Rank'] = BAR.index+1

BAR['FP1_DeltaToFastest'] = BAR['FP1_BestTime(s)'] - BAR['FP1_BestTime(s)'].min()
BAR['FP2_DeltaToFastest'] = BAR['FP2_BestTime(s)'] - BAR['FP2_BestTime(s)'].min()
BAR['FP3_DeltaToFastest'] = BAR['FP3_BestTime(s)'] - BAR['FP3_BestTime(s)'].min()

BAR=BAR.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
BAR['Sector1_Rank'] = BAR.index+1
BAR=BAR.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
BAR['Sector2_Rank'] = BAR.index+1
BAR=BAR.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
BAR['Sector3_Rank'] = BAR.index+1

BAR['CombinedSectorTime'] = BAR['Sector1Time(s)']+BAR['Sector2Time(s)']+BAR['Sector3Time(s)']
BAR['CombinedSectorDelta'] = BAR['CombinedSectorTime']-BAR['CombinedSectorTime'].min()

BAR=BAR.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
BAR['LapTime_Rank'] = BAR.index+1

BAR['DeltaToFastestLap'] = BAR['Average_Laptime(s)'] - BAR['Average_Laptime(s)'].min()

BAR['StartXConst'] = BAR['Starting_Pos']*BAR['ConstructorPoints']
BAR['DriXConst'] = BAR['DriverPoints']*BAR['ConstructorPoints']
BAR['FP3XStart'] = BAR['FP3_Rank']*BAR['Starting_Pos']


BAR = BAR.sort_values('Driver', ascending=True).reset_index(drop=True)



AUA.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
AUA['FP1_BestTime(s)'].fillna(AUA['FP1_BestTime(s)'].median(),inplace=True)
AUA['FP2_BestTime(s)'].fillna(AUA['FP2_BestTime(s)'].median(),inplace=True)
AUA['FP3_BestTime(s)'].fillna(AUA['FP3_BestTime(s)'].median(),inplace=True)
AUA['Sector1Time(s)'].fillna(AUA['Sector1Time(s)'].median(),inplace=True)
AUA['Sector2Time(s)'].fillna(AUA['Sector2Time(s)'].median(),inplace=True)
AUA['Sector3Time(s)'].fillna(AUA['Sector3Time(s)'].median(),inplace=True)
AUA['Average_Laptime(s)'].fillna(AUA['Average_Laptime(s)'].mean(),inplace=True)
AUA['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

AUA=AUA.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
AUA['FP1_Rank'] = AUA.index+1
AUA=AUA.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
AUA['FP2_Rank'] = AUA.index+1
AUA=AUA.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
AUA['FP3_Rank'] = AUA.index+1

AUA['FP1_DeltaToFastest'] = AUA['FP1_BestTime(s)'] - AUA['FP1_BestTime(s)'].min()
AUA['FP2_DeltaToFastest'] = AUA['FP2_BestTime(s)'] - AUA['FP2_BestTime(s)'].min()
AUA['FP3_DeltaToFastest'] = AUA['FP3_BestTime(s)'] - AUA['FP3_BestTime(s)'].min()

AUA=AUA.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
AUA['Sector1_Rank'] = AUA.index+1
AUA=AUA.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
AUA['Sector2_Rank'] = AUA.index+1
AUA=AUA.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
AUA['Sector3_Rank'] = AUA.index+1

AUA['CombinedSectorTime'] = AUA['Sector1Time(s)']+AUA['Sector2Time(s)']+AUA['Sector3Time(s)']
AUA['CombinedSectorDelta'] = AUA['CombinedSectorTime']-AUA['CombinedSectorTime'].min()

AUA=AUA.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
AUA['LapTime_Rank'] = AUA.index+1

AUA['DeltaToFastestLap'] = AUA['Average_Laptime(s)'] - AUA['Average_Laptime(s)'].min()

AUA['StartXConst'] = AUA['Starting_Pos']*AUA['ConstructorPoints']
AUA['DriXConst'] = AUA['DriverPoints']*AUA['ConstructorPoints']
AUA['FP3XStart'] = AUA['FP3_Rank']*AUA['Starting_Pos']


AUA = AUA.sort_values('Driver', ascending=True).reset_index(drop=True)

BRI.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
BRI['FP1_BestTime(s)'].fillna(BRI['FP1_BestTime(s)'].median(),inplace=True)
BRI['FP2_BestTime(s)'].fillna(BRI['FP2_BestTime(s)'].median(),inplace=True)
BRI['FP3_BestTime(s)'].fillna(BRI['FP3_BestTime(s)'].median(),inplace=True)
BRI['Sector1Time(s)'].fillna(BRI['Sector1Time(s)'].median(),inplace=True)
BRI['Sector2Time(s)'].fillna(BRI['Sector2Time(s)'].median(),inplace=True)
BRI['Sector3Time(s)'].fillna(BRI['Sector3Time(s)'].median(),inplace=True)
BRI['Average_Laptime(s)'].fillna(BRI['Average_Laptime(s)'].mean(),inplace=True)
BRI['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

BRI=BRI.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
BRI['FP1_Rank'] = BRI.index+1
BRI=BRI.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
BRI['FP2_Rank'] = BRI.index+1
BRI=BRI.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
BRI['FP3_Rank'] = BRI.index+1

BRI['FP1_DeltaToFastest'] = BRI['FP1_BestTime(s)'] - BRI['FP1_BestTime(s)'].min()
BRI['FP2_DeltaToFastest'] = BRI['FP2_BestTime(s)'] - BRI['FP2_BestTime(s)'].min()
BRI['FP3_DeltaToFastest'] = BRI['FP3_BestTime(s)'] - BRI['FP3_BestTime(s)'].min()

BRI=BRI.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
BRI['Sector1_Rank'] = BRI.index+1
BRI=BRI.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
BRI['Sector2_Rank'] = BRI.index+1
BRI=BRI.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
BRI['Sector3_Rank'] = BRI.index+1

BRI['CombinedSectorTime'] = BRI['Sector1Time(s)']+BRI['Sector2Time(s)']+BRI['Sector3Time(s)']
BRI['CombinedSectorDelta'] = BRI['CombinedSectorTime']-BRI['CombinedSectorTime'].min()

BRI=BRI.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
BRI['LapTime_Rank'] = BRI.index+1

BRI['DeltaToFastestLap'] = BRI['Average_Laptime(s)'] - BRI['Average_Laptime(s)'].min()

BRI['StartXConst'] = BRI['Starting_Pos']*BRI['ConstructorPoints']
BRI['DriXConst'] = BRI['DriverPoints']*BRI['ConstructorPoints']
BRI['FP3XStart'] = BRI['FP3_Rank']*BRI['Starting_Pos']


BRI = BRI.sort_values('Driver', ascending=True).reset_index(drop=True)


BEL.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
BEL['FP1_BestTime(s)'].fillna(BEL['FP1_BestTime(s)'].median(),inplace=True)
BEL['FP2_BestTime(s)'].fillna(BEL['FP2_BestTime(s)'].median(),inplace=True)
BEL['FP3_BestTime(s)'].fillna(BEL['FP3_BestTime(s)'].median(),inplace=True)
BEL['Sector1Time(s)'].fillna(BEL['Sector1Time(s)'].median(),inplace=True)
BEL['Sector2Time(s)'].fillna(BEL['Sector2Time(s)'].median(),inplace=True)
BEL['Sector3Time(s)'].fillna(BEL['Sector3Time(s)'].median(),inplace=True)
BEL['Average_Laptime(s)'].fillna(BEL['Average_Laptime(s)'].mean(),inplace=True)
BEL['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

BEL=BEL.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
BEL['FP1_Rank'] = BEL.index+1
BEL=BEL.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
BEL['FP2_Rank'] = BEL.index+1
BEL=BEL.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
BEL['FP3_Rank'] = BEL.index+1

BEL['FP1_DeltaToFastest'] = BEL['FP1_BestTime(s)'] - BEL['FP1_BestTime(s)'].min()
BEL['FP2_DeltaToFastest'] = BEL['FP2_BestTime(s)'] - BEL['FP2_BestTime(s)'].min()
BEL['FP3_DeltaToFastest'] = BEL['FP3_BestTime(s)'] - BEL['FP3_BestTime(s)'].min()

BEL=BEL.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
BEL['Sector1_Rank'] = BEL.index+1
BEL=BEL.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
BEL['Sector2_Rank'] = BEL.index+1
BEL=BEL.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
BEL['Sector3_Rank'] = BEL.index+1

BEL['CombinedSectorTime'] = BEL['Sector1Time(s)']+BEL['Sector2Time(s)']+BEL['Sector3Time(s)']
BEL['CombinedSectorDelta'] = BEL['CombinedSectorTime']-BEL['CombinedSectorTime'].min()

BEL=BEL.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
BEL['LapTime_Rank'] = BEL.index+1

BEL['DeltaToFastestLap'] = BEL['Average_Laptime(s)'] - BEL['Average_Laptime(s)'].min()

BEL['StartXConst'] = BEL['Starting_Pos']*BEL['ConstructorPoints']
BEL['DriXConst'] = BEL['DriverPoints']*BEL['ConstructorPoints']
BEL['FP3XStart'] = BEL['FP3_Rank']*BEL['Starting_Pos']


BEL = BEL.sort_values('Driver', ascending=True).reset_index(drop=True)

HUN.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
HUN['FP1_BestTime(s)'].fillna(HUN['FP1_BestTime(s)'].median(),inplace=True)
HUN['FP2_BestTime(s)'].fillna(HUN['FP2_BestTime(s)'].median(),inplace=True)
HUN['FP3_BestTime(s)'].fillna(HUN['FP3_BestTime(s)'].median(),inplace=True)
HUN['Sector1Time(s)'].fillna(HUN['Sector1Time(s)'].median(),inplace=True)
HUN['Sector2Time(s)'].fillna(HUN['Sector2Time(s)'].median(),inplace=True)
HUN['Sector3Time(s)'].fillna(HUN['Sector3Time(s)'].median(),inplace=True)
HUN['Average_Laptime(s)'].fillna(HUN['Average_Laptime(s)'].mean(),inplace=True)
HUN['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

HUN=HUN.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
HUN['FP1_Rank'] = HUN.index+1
HUN=HUN.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
HUN['FP2_Rank'] = HUN.index+1
HUN=HUN.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
HUN['FP3_Rank'] = HUN.index+1

HUN['FP1_DeltaToFastest'] = HUN['FP1_BestTime(s)'] - HUN['FP1_BestTime(s)'].min()
HUN['FP2_DeltaToFastest'] = HUN['FP2_BestTime(s)'] - HUN['FP2_BestTime(s)'].min()
HUN['FP3_DeltaToFastest'] = HUN['FP3_BestTime(s)'] - HUN['FP3_BestTime(s)'].min()

HUN=HUN.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
HUN['Sector1_Rank'] = HUN.index+1
HUN=HUN.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
HUN['Sector2_Rank'] = HUN.index+1
HUN=HUN.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
HUN['Sector3_Rank'] = HUN.index+1

HUN['CombinedSectorTime'] = HUN['Sector1Time(s)']+HUN['Sector2Time(s)']+HUN['Sector3Time(s)']
HUN['CombinedSectorDelta'] = HUN['CombinedSectorTime']-HUN['CombinedSectorTime'].min()

HUN=HUN.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
HUN['LapTime_Rank'] = HUN.index+1

HUN['DeltaToFastestLap'] = HUN['Average_Laptime(s)'] - HUN['Average_Laptime(s)'].min()

HUN['StartXConst'] = HUN['Starting_Pos']*HUN['ConstructorPoints']
HUN['DriXConst'] = HUN['DriverPoints']*HUN['ConstructorPoints']
HUN['FP3XStart'] = HUN['FP3_Rank']*HUN['Starting_Pos']


HUN = HUN.sort_values('Driver', ascending=True).reset_index(drop=True)

NED.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
NED['FP1_BestTime(s)'].fillna(NED['FP1_BestTime(s)'].median(),inplace=True)
NED['FP2_BestTime(s)'].fillna(NED['FP2_BestTime(s)'].median(),inplace=True)
NED['FP3_BestTime(s)'].fillna(NED['FP3_BestTime(s)'].median(),inplace=True)
NED['Sector1Time(s)'].fillna(NED['Sector1Time(s)'].median(),inplace=True)
NED['Sector2Time(s)'].fillna(NED['Sector2Time(s)'].median(),inplace=True)
NED['Sector3Time(s)'].fillna(NED['Sector3Time(s)'].median(),inplace=True)
NED['Average_Laptime(s)'].fillna(NED['Average_Laptime(s)'].mean(),inplace=True)
NED['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

NED=NED.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
NED['FP1_Rank'] = NED.index+1
NED=NED.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
NED['FP2_Rank'] = NED.index+1
NED=NED.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
NED['FP3_Rank'] = NED.index+1

NED['FP1_DeltaToFastest'] = NED['FP1_BestTime(s)'] - NED['FP1_BestTime(s)'].min()
NED['FP2_DeltaToFastest'] = NED['FP2_BestTime(s)'] - NED['FP2_BestTime(s)'].min()
NED['FP3_DeltaToFastest'] = NED['FP3_BestTime(s)'] - NED['FP3_BestTime(s)'].min()

NED=NED.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
NED['Sector1_Rank'] = NED.index+1
NED=NED.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
NED['Sector2_Rank'] = NED.index+1
NED=NED.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
NED['Sector3_Rank'] = NED.index+1

NED['CombinedSectorTime'] = NED['Sector1Time(s)']+NED['Sector2Time(s)']+NED['Sector3Time(s)']
NED['CombinedSectorDelta'] = NED['CombinedSectorTime']-NED['CombinedSectorTime'].min()

NED=NED.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
NED['LapTime_Rank'] = NED.index+1

NED['DeltaToFastestLap'] = NED['Average_Laptime(s)'] - NED['Average_Laptime(s)'].min()

NED['StartXConst'] = NED['Starting_Pos']*NED['ConstructorPoints']
NED['DriXConst'] = NED['DriverPoints']*NED['ConstructorPoints']
NED['FP3XStart'] = NED['FP3_Rank']*NED['Starting_Pos']


NED = NED.sort_values('Driver', ascending=True).reset_index(drop=True)




ITL.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
ITL['FP1_BestTime(s)'].fillna(ITL['FP1_BestTime(s)'].median(),inplace=True)
ITL['FP2_BestTime(s)'].fillna(ITL['FP2_BestTime(s)'].median(),inplace=True)
ITL['FP3_BestTime(s)'].fillna(ITL['FP3_BestTime(s)'].median(),inplace=True)
ITL['Sector1Time(s)'].fillna(ITL['Sector1Time(s)'].median(),inplace=True)
ITL['Sector2Time(s)'].fillna(ITL['Sector2Time(s)'].median(),inplace=True)
ITL['Sector3Time(s)'].fillna(ITL['Sector3Time(s)'].median(),inplace=True)
ITL['Average_Laptime(s)'].fillna(ITL['Average_Laptime(s)'].mean(),inplace=True)
ITL['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

ITL=ITL.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
ITL['FP1_Rank'] = ITL.index+1
ITL=ITL.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
ITL['FP2_Rank'] = ITL.index+1
ITL=ITL.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
ITL['FP3_Rank'] = ITL.index+1

ITL['FP1_DeltaToFastest'] = ITL['FP1_BestTime(s)'] - ITL['FP1_BestTime(s)'].min()
ITL['FP2_DeltaToFastest'] = ITL['FP2_BestTime(s)'] - ITL['FP2_BestTime(s)'].min()
ITL['FP3_DeltaToFastest'] = ITL['FP3_BestTime(s)'] - ITL['FP3_BestTime(s)'].min()

ITL=ITL.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
ITL['Sector1_Rank'] = ITL.index+1
ITL=ITL.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
ITL['Sector2_Rank'] = ITL.index+1
ITL=ITL.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
ITL['Sector3_Rank'] = ITL.index+1

ITL['CombinedSectorTime'] = ITL['Sector1Time(s)']+ITL['Sector2Time(s)']+ITL['Sector3Time(s)']
ITL['CombinedSectorDelta'] = ITL['CombinedSectorTime']-ITL['CombinedSectorTime'].min()

ITL=ITL.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
ITL['LapTime_Rank'] = ITL.index+1

ITL['DeltaToFastestLap'] = ITL['Average_Laptime(s)'] - ITL['Average_Laptime(s)'].min()

ITL['StartXConst'] = ITL['Starting_Pos']*ITL['ConstructorPoints']
ITL['DriXConst'] = ITL['DriverPoints']*ITL['ConstructorPoints']
ITL['FP3XStart'] = ITL['FP3_Rank']*ITL['Starting_Pos']


ITL = ITL.sort_values('Driver', ascending=True).reset_index(drop=True)



SPA.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
SPA['FP1_BestTime(s)'].fillna(SPA['FP1_BestTime(s)'].median(),inplace=True)
SPA['FP2_BestTime(s)'].fillna(SPA['FP2_BestTime(s)'].median(),inplace=True)
SPA['FP3_BestTime(s)'].fillna(SPA['FP3_BestTime(s)'].median(),inplace=True)
SPA['Sector1Time(s)'].fillna(SPA['Sector1Time(s)'].median(),inplace=True)
SPA['Sector2Time(s)'].fillna(SPA['Sector2Time(s)'].median(),inplace=True)
SPA['Sector3Time(s)'].fillna(SPA['Sector3Time(s)'].median(),inplace=True)
SPA['Average_Laptime(s)'].fillna(SPA['Average_Laptime(s)'].mean(),inplace=True)
SPA['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

SPA=SPA.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
SPA['FP1_Rank'] = SPA.index+1
SPA=SPA.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
SPA['FP2_Rank'] = SPA.index+1
SPA=SPA.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
SPA['FP3_Rank'] = SPA.index+1

SPA['FP1_DeltaToFastest'] = SPA['FP1_BestTime(s)'] - SPA['FP1_BestTime(s)'].min()
SPA['FP2_DeltaToFastest'] = SPA['FP2_BestTime(s)'] - SPA['FP2_BestTime(s)'].min()
SPA['FP3_DeltaToFastest'] = SPA['FP3_BestTime(s)'] - SPA['FP3_BestTime(s)'].min()

SPA=SPA.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
SPA['Sector1_Rank'] = SPA.index+1
SPA=SPA.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
SPA['Sector2_Rank'] = SPA.index+1
SPA=SPA.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
SPA['Sector3_Rank'] = SPA.index+1

SPA['CombinedSectorTime'] = SPA['Sector1Time(s)']+SPA['Sector2Time(s)']+SPA['Sector3Time(s)']
SPA['CombinedSectorDelta'] = SPA['CombinedSectorTime']-SPA['CombinedSectorTime'].min()

SPA=SPA.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
SPA['LapTime_Rank'] = SPA.index+1

SPA['DeltaToFastestLap'] = SPA['Average_Laptime(s)'] - SPA['Average_Laptime(s)'].min()

SPA['StartXConst'] = SPA['Starting_Pos']*SPA['ConstructorPoints']
SPA['DriXConst'] = SPA['DriverPoints']*SPA['ConstructorPoints']
SPA['FP3XStart'] = SPA['FP3_Rank']*SPA['Starting_Pos']


SPA = SPA.sort_values('Driver', ascending=True).reset_index(drop=True)



AZE.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
AZE['FP1_BestTime(s)'].fillna(AZE['FP1_BestTime(s)'].median(),inplace=True)
AZE['FP2_BestTime(s)'].fillna(AZE['FP2_BestTime(s)'].median(),inplace=True)
AZE['FP3_BestTime(s)'].fillna(AZE['FP3_BestTime(s)'].median(),inplace=True)
AZE['Sector1Time(s)'].fillna(AZE['Sector1Time(s)'].median(),inplace=True)
AZE['Sector2Time(s)'].fillna(AZE['Sector2Time(s)'].median(),inplace=True)
AZE['Sector3Time(s)'].fillna(AZE['Sector3Time(s)'].median(),inplace=True)
AZE['Average_Laptime(s)'].fillna(AZE['Average_Laptime(s)'].mean(),inplace=True)
AZE['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

AZE=AZE.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
AZE['FP1_Rank'] = AZE.index+1
AZE=AZE.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
AZE['FP2_Rank'] = AZE.index+1
AZE=AZE.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
AZE['FP3_Rank'] = AZE.index+1

AZE['FP1_DeltaToFastest'] = AZE['FP1_BestTime(s)'] - AZE['FP1_BestTime(s)'].min()
AZE['FP2_DeltaToFastest'] = AZE['FP2_BestTime(s)'] - AZE['FP2_BestTime(s)'].min()
AZE['FP3_DeltaToFastest'] = AZE['FP3_BestTime(s)'] - AZE['FP3_BestTime(s)'].min()

AZE=AZE.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
AZE['Sector1_Rank'] = AZE.index+1
AZE=AZE.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
AZE['Sector2_Rank'] = AZE.index+1
AZE=AZE.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
AZE['Sector3_Rank'] = AZE.index+1

AZE['CombinedSectorTime'] = AZE['Sector1Time(s)']+AZE['Sector2Time(s)']+AZE['Sector3Time(s)']
AZE['CombinedSectorDelta'] = AZE['CombinedSectorTime']-AZE['CombinedSectorTime'].min()

AZE=AZE.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
AZE['LapTime_Rank'] = AZE.index+1

AZE['DeltaToFastestLap'] = AZE['Average_Laptime(s)'] - AZE['Average_Laptime(s)'].min()

AZE['StartXConst'] = AZE['Starting_Pos']*AZE['ConstructorPoints']
AZE['DriXConst'] = AZE['DriverPoints']*AZE['ConstructorPoints']
AZE['FP3XStart'] = AZE['FP3_Rank']*AZE['Starting_Pos']


AZE = AZE.sort_values('Driver', ascending=True).reset_index(drop=True)



BAH.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
BAH['FP1_BestTime(s)'].fillna(BAH['FP1_BestTime(s)'].median(),inplace=True)
BAH['FP2_BestTime(s)'].fillna(BAH['FP2_BestTime(s)'].median(),inplace=True)
BAH['FP3_BestTime(s)'].fillna(BAH['FP3_BestTime(s)'].median(),inplace=True)
BAH['Sector1Time(s)'].fillna(BAH['Sector1Time(s)'].median(),inplace=True)
BAH['Sector2Time(s)'].fillna(BAH['Sector2Time(s)'].median(),inplace=True)
BAH['Sector3Time(s)'].fillna(BAH['Sector3Time(s)'].median(),inplace=True)
BAH['Average_Laptime(s)'].fillna(BAH['Average_Laptime(s)'].mean(),inplace=True)
BAH['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

BAH=BAH.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
BAH['FP1_Rank'] = BAH.index+1
BAH=BAH.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
BAH['FP2_Rank'] = BAH.index+1
BAH=BAH.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
BAH['FP3_Rank'] = BAH.index+1

BAH['FP1_DeltaToFastest'] = BAH['FP1_BestTime(s)'] - BAH['FP1_BestTime(s)'].min()
BAH['FP2_DeltaToFastest'] = BAH['FP2_BestTime(s)'] - BAH['FP2_BestTime(s)'].min()
BAH['FP3_DeltaToFastest'] = BAH['FP3_BestTime(s)'] - BAH['FP3_BestTime(s)'].min()

BAH=BAH.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
BAH['Sector1_Rank'] = BAH.index+1
BAH=BAH.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
BAH['Sector2_Rank'] = BAH.index+1
BAH=BAH.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
BAH['Sector3_Rank'] = BAH.index+1

BAH['CombinedSectorTime'] = BAH['Sector1Time(s)']+BAH['Sector2Time(s)']+BAH['Sector3Time(s)']
BAH['CombinedSectorDelta'] = BAH['CombinedSectorTime']-BAH['CombinedSectorTime'].min()

BAH=BAH.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
BAH['LapTime_Rank'] = BAH.index+1

BAH['DeltaToFastestLap'] = BAH['Average_Laptime(s)'] - BAH['Average_Laptime(s)'].min()

BAH['StartXConst'] = BAH['Starting_Pos']*BAH['ConstructorPoints']
BAH['DriXConst'] = BAH['DriverPoints']*BAH['ConstructorPoints']
BAH['FP3XStart'] = BAH['FP3_Rank']*BAH['Starting_Pos']


BAH = BAH.sort_values('Driver', ascending=True).reset_index(drop=True)



SIN.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
SIN['FP1_BestTime(s)'].fillna(SIN['FP1_BestTime(s)'].median(),inplace=True)
SIN['FP2_BestTime(s)'].fillna(SIN['FP2_BestTime(s)'].median(),inplace=True)
SIN['FP3_BestTime(s)'].fillna(SIN['FP3_BestTime(s)'].median(),inplace=True)
SIN['Sector1Time(s)'].fillna(SIN['Sector1Time(s)'].median(),inplace=True)
SIN['Sector2Time(s)'].fillna(SIN['Sector2Time(s)'].median(),inplace=True)
SIN['Sector3Time(s)'].fillna(SIN['Sector3Time(s)'].median(),inplace=True)
SIN['Average_Laptime(s)'].fillna(SIN['Average_Laptime(s)'].mean(),inplace=True)
SIN['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

SIN=SIN.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
SIN['FP1_Rank'] = SIN.index+1
SIN=SIN.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
SIN['FP2_Rank'] = SIN.index+1
SIN=SIN.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
SIN['FP3_Rank'] = SIN.index+1

SIN['FP1_DeltaToFastest'] = SIN['FP1_BestTime(s)'] - SIN['FP1_BestTime(s)'].min()
SIN['FP2_DeltaToFastest'] = SIN['FP2_BestTime(s)'] - SIN['FP2_BestTime(s)'].min()
SIN['FP3_DeltaToFastest'] = SIN['FP3_BestTime(s)'] - SIN['FP3_BestTime(s)'].min()

SIN=SIN.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
SIN['Sector1_Rank'] = SIN.index+1
SIN=SIN.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
SIN['Sector2_Rank'] = SIN.index+1
SIN=SIN.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
SIN['Sector3_Rank'] = SIN.index+1

SIN['CombinedSectorTime'] = SIN['Sector1Time(s)']+SIN['Sector2Time(s)']+SIN['Sector3Time(s)']
SIN['CombinedSectorDelta'] = SIN['CombinedSectorTime']-SIN['CombinedSectorTime'].min()

SIN=SIN.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
SIN['LapTime_Rank'] = SIN.index+1

SIN['DeltaToFastestLap'] = SIN['Average_Laptime(s)'] - SIN['Average_Laptime(s)'].min()

SIN['StartXConst'] = SIN['Starting_Pos']*SIN['ConstructorPoints']
SIN['DriXConst'] = SIN['DriverPoints']*SIN['ConstructorPoints']
SIN['FP3XStart'] = SIN['FP3_Rank']*SIN['Starting_Pos']


SIN = SIN.sort_values('Driver', ascending=True).reset_index(drop=True)


USA.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
USA['FP1_BestTime(s)'].fillna(USA['FP1_BestTime(s)'].median(),inplace=True)
USA['FP2_BestTime(s)'].fillna(USA['FP2_BestTime(s)'].median(),inplace=True)
USA['FP3_BestTime(s)'].fillna(USA['FP3_BestTime(s)'].median(),inplace=True)
USA['Sector1Time(s)'].fillna(USA['Sector1Time(s)'].median(),inplace=True)
USA['Sector2Time(s)'].fillna(USA['Sector2Time(s)'].median(),inplace=True)
USA['Sector3Time(s)'].fillna(USA['Sector3Time(s)'].median(),inplace=True)
USA['Average_Laptime(s)'].fillna(USA['Average_Laptime(s)'].mean(),inplace=True)
USA['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

USA=USA.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
USA['FP1_Rank'] = USA.index+1
USA=USA.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
USA['FP2_Rank'] = USA.index+1
USA=USA.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
USA['FP3_Rank'] = USA.index+1

USA['FP1_DeltaToFastest'] = USA['FP1_BestTime(s)'] - USA['FP1_BestTime(s)'].min()
USA['FP2_DeltaToFastest'] = USA['FP2_BestTime(s)'] - USA['FP2_BestTime(s)'].min()
USA['FP3_DeltaToFastest'] = USA['FP3_BestTime(s)'] - USA['FP3_BestTime(s)'].min()

USA=USA.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
USA['Sector1_Rank'] = USA.index+1
USA=USA.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
USA['Sector2_Rank'] = USA.index+1
USA=USA.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
USA['Sector3_Rank'] = USA.index+1

USA['CombinedSectorTime'] = USA['Sector1Time(s)']+USA['Sector2Time(s)']+USA['Sector3Time(s)']
USA['CombinedSectorDelta'] = USA['CombinedSectorTime']-USA['CombinedSectorTime'].min()

USA=USA.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
USA['LapTime_Rank'] = USA.index+1

USA['DeltaToFastestLap'] = USA['Average_Laptime(s)'] - USA['Average_Laptime(s)'].min()

USA['StartXConst'] = USA['Starting_Pos']*USA['ConstructorPoints']
USA['DriXConst'] = USA['DriverPoints']*USA['ConstructorPoints']
USA['FP3XStart'] = USA['FP3_Rank']*USA['Starting_Pos']


USA = USA.sort_values('Driver', ascending=True).reset_index(drop=True)




MEX.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
MEX['FP1_BestTime(s)'].fillna(MEX['FP1_BestTime(s)'].median(),inplace=True)
MEX['FP2_BestTime(s)'].fillna(MEX['FP2_BestTime(s)'].median(),inplace=True)
MEX['FP3_BestTime(s)'].fillna(MEX['FP3_BestTime(s)'].median(),inplace=True)
MEX['Sector1Time(s)'].fillna(MEX['Sector1Time(s)'].median(),inplace=True)
MEX['Sector2Time(s)'].fillna(MEX['Sector2Time(s)'].median(),inplace=True)
MEX['Sector3Time(s)'].fillna(MEX['Sector3Time(s)'].median(),inplace=True)
MEX['Average_Laptime(s)'].fillna(MEX['Average_Laptime(s)'].mean(),inplace=True)
MEX['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

MEX=MEX.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
MEX['FP1_Rank'] = MEX.index+1
MEX=MEX.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
MEX['FP2_Rank'] = MEX.index+1
MEX=MEX.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
MEX['FP3_Rank'] = MEX.index+1

MEX['FP1_DeltaToFastest'] = MEX['FP1_BestTime(s)'] - MEX['FP1_BestTime(s)'].min()
MEX['FP2_DeltaToFastest'] = MEX['FP2_BestTime(s)'] - MEX['FP2_BestTime(s)'].min()
MEX['FP3_DeltaToFastest'] = MEX['FP3_BestTime(s)'] - MEX['FP3_BestTime(s)'].min()

MEX=MEX.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
MEX['Sector1_Rank'] = MEX.index+1
MEX=MEX.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
MEX['Sector2_Rank'] = MEX.index+1
MEX=MEX.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
MEX['Sector3_Rank'] = MEX.index+1

MEX['CombinedSectorTime'] = MEX['Sector1Time(s)']+MEX['Sector2Time(s)']+MEX['Sector3Time(s)']
MEX['CombinedSectorDelta'] = MEX['CombinedSectorTime']-MEX['CombinedSectorTime'].min()

MEX=MEX.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
MEX['LapTime_Rank'] = MEX.index+1

MEX['DeltaToFastestLap'] = MEX['Average_Laptime(s)'] - MEX['Average_Laptime(s)'].min()

MEX['StartXConst'] = MEX['Starting_Pos']*MEX['ConstructorPoints']
MEX['DriXConst'] = MEX['DriverPoints']*MEX['ConstructorPoints']
MEX['FP3XStart'] = MEX['FP3_Rank']*MEX['Starting_Pos']


MEX = MEX.sort_values('Driver', ascending=True).reset_index(drop=True)



BRA.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
BRA['FP1_BestTime(s)'].fillna(BRA['FP1_BestTime(s)'].median(),inplace=True)
BRA['FP2_BestTime(s)'].fillna(BRA['FP2_BestTime(s)'].median(),inplace=True)
BRA['FP3_BestTime(s)'].fillna(BRA['FP3_BestTime(s)'].median(),inplace=True)
BRA['Sector1Time(s)'].fillna(BRA['Sector1Time(s)'].median(),inplace=True)
BRA['Sector2Time(s)'].fillna(BRA['Sector2Time(s)'].median(),inplace=True)
BRA['Sector3Time(s)'].fillna(BRA['Sector3Time(s)'].median(),inplace=True)
BRA['Average_Laptime(s)'].fillna(BRA['Average_Laptime(s)'].mean(),inplace=True)
BRA['AveragePointsFromLast3Races'].fillna(0,inplace=True)

print("Data Cleaning Done")

BRA=BRA.sort_values('FP1_BestTime(s)', ascending=True).reset_index(drop=True)
BRA['FP1_Rank'] = BRA.index+1
BRA=BRA.sort_values('FP2_BestTime(s)', ascending=True).reset_index(drop=True)
BRA['FP2_Rank'] = BRA.index+1
BRA=BRA.sort_values('FP3_BestTime(s)', ascending=True).reset_index(drop=True)
BRA['FP3_Rank'] = BRA.index+1

BRA['FP1_DeltaToFastest'] = BRA['FP1_BestTime(s)'] - BRA['FP1_BestTime(s)'].min()
BRA['FP2_DeltaToFastest'] = BRA['FP2_BestTime(s)'] - BRA['FP2_BestTime(s)'].min()
BRA['FP3_DeltaToFastest'] = BRA['FP3_BestTime(s)'] - BRA['FP3_BestTime(s)'].min()

BRA=BRA.sort_values('Sector1Time(s)', ascending=True).reset_index(drop=True)
BRA['Sector1_Rank'] = BRA.index+1
BRA=BRA.sort_values('Sector2Time(s)', ascending=True).reset_index(drop=True)
BRA['Sector2_Rank'] = BRA.index+1
BRA=BRA.sort_values('Sector3Time(s)', ascending=True).reset_index(drop=True)
BRA['Sector3_Rank'] = BRA.index+1

BRA['CombinedSectorTime'] = BRA['Sector1Time(s)']+BRA['Sector2Time(s)']+BRA['Sector3Time(s)']
BRA['CombinedSectorDelta'] = BRA['CombinedSectorTime']-BRA['CombinedSectorTime'].min()

BRA=BRA.sort_values('Average_Laptime(s)', ascending=True).reset_index(drop=True)
BRA['LapTime_Rank'] = BRA.index+1

BRA['DeltaToFastestLap'] = BRA['Average_Laptime(s)'] - BRA['Average_Laptime(s)'].min()

BRA['StartXConst'] = BRA['Starting_Pos']*BRA['ConstructorPoints']
BRA['DriXConst'] = BRA['DriverPoints']*BRA['ConstructorPoints']
BRA['FP3XStart'] = BRA['FP3_Rank']*BRA['Starting_Pos']


BRA = BRA.sort_values('Driver', ascending=True).reset_index(drop=True)



LAS.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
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



QAT.dropna(subset=['Qualifying_Time(s)','Race_Result'],inplace=True)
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



TRA = pd.concat([AUS,CHI,JAP,MIA,CAN,MON,BAR,AUA,BRI,BEL,HUN,NED,ITL,SPA,AZE,BAH,SIN,USA,MEX,BRA,LAS,QAT],axis=0)   #Add the race initals


plt.figure(figsize=(10,8))
sns.heatmap(TRA.iloc[:,2:].corr(method='spearman'), cmap='turbo')

plt.title('Correlation Between Features After Feature Engineering (Spearman)', fontsize=22, fontweight='bold',pad=20)
plt.savefig(f'{File_Path}/Plots/Correlation_Heatmap_After_Feature_Engineering.png', dpi=300, bbox_inches='tight')

corr = TRA.iloc[:,2:].corr(method='spearman')[['Race_Result']]
plt.figure(figsize=(10,8))
plt.title('Correlation of Features with Race Result After Feature Engineering (Spearman)', fontsize=22, fontweight='bold',pad=20)
sns.heatmap(corr, annot=True, cmap='turbo')
plt.savefig(f'{File_Path}/Plots/Feature_RaceResult_Correlation_After_Feature_Engineering.png', dpi=300, bbox_inches='tight')


TRA.to_csv(f"{File_Path}Data/TrainingData.csv",index=False)

