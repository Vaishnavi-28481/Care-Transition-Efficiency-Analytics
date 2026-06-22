import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("data/HHS_Unaccompanied_Alien_Children_Program.csv")
print(df.head())

print(df.shape)
print(df.columns)
print(df.info())
print(df.isnull().sum())

df = df.dropna(how='all')

print(df.isnull().sum())

print(df.duplicated().sum())

df = df.drop_duplicates()


df["Date"] = pd.to_datetime(df["Date"])
print(df["Date"].dtype)


df.rename(columns={
    "Children apprehended and placed in CBP custody*":"Apprehended",
    "Children in CBP custody":"CBP_Custody",
    "Children transferred out of CBP custody":"Transferred",
    "Children in HHS Care":"HHS_Care",
    "Children discharged from HHS Care":"Discharged"
}, inplace=True)

print(df.columns)

print(df["HHS_Care"].dtype)


df["HHS_Care"] = (
    df["HHS_Care"]
    .str.replace(",", "")
    .astype(int)
)
print(df["HHS_Care"].dtype)

print(df.describe())
# df.to_csv("care_pipeline_clean.csv", index=False)




df["Transfer_Efficiency"] = (
    df["Transferred"]/df["CBP_Custody"]
)*100

df["Discharged_Effectiveness"] = (
    df["Discharged"]/df["HHS_Care"]
)*100

df["Pipeline_Throughput"] = (
    df["Discharged"]/df["Apprehended"]
)*100

df["Backlog"] = (
    df["CBP_Custody"]+df["HHS_Care"]
)

df["Net_Accumulation"] = (
    df["Apprehended"]-df["Discharged"]
)

print(df["Transfer_Efficiency"])
print(df["Discharged_Effectiveness"])
print(df["Pipeline_Throughput"])
print(df["Backlog"])
print(df["Net_Accumulation"])

print(df.head())

print(df[[
    "Transfer_Efficiency",
    "Discharged_Effectiveness",
    "Pipeline_Throughput",
    "Backlog",
    "Net_Accumulation"
]].describe())

print(df[df["Apprehended"]==0])


df["Pipeline_Throughput"]=np.where(
    df["Apprehended"]==0,
    np.nan,
    (df["Discharged"]/df["Apprehended"])*100
)
print(df["Pipeline_Throughput"].describe())

print(df["Apprehended"].sum())
print(df["Discharged"].sum())
print(df["Transferred"].sum())
print(df["Transfer_Efficiency"].mean())
print(df["Discharged_Effectiveness"].mean())
print(df["Backlog"].mean())

print(df.loc[df["Backlog"].idxmax()])
print(df.loc[df["Transfer_Efficiency"].idxmin()])
print(df.loc[df["Transfer_Efficiency"].idxmax()])
print(df.loc[df["Discharged"].idxmax()])

df["Month"]=df["Date"].dt.to_period("M")
print(df["Month"])
monthly_summary=(
    df.groupby("Month")
    .agg({
        "Apprehended":"sum",
        "Discharged":"sum",
        "Transferred":"sum",
        "Backlog":"sum",
    })
    .reset_index()
)

print(monthly_summary)

df["Bottleneck_Flag"]=np.where(
    df["Net_Accumulation"]>0,
    "Critical",
    "Normal"
)

print(df["Bottleneck_Flag"].value_counts())

df.to_csv("care_pipeline_final.csv", index=False)

print("Total Apprehended:", df["Apprehended"].sum())
print("Total Transferred:", df["Transferred"].sum())
print("Total Discharged:", df["Discharged"].sum())
print("Average Transfer Efficiency:", df["Transfer_Efficiency"].mean())
print("Average Discharge Effectiveness:", df["Discharged_Effectiveness"].mean())
print("Average Backlog:", df["Backlog"].mean())

df["Month"] = df["Date"].dt.to_period("M")

monthly_summary = df.groupby("Month").agg({
    "Apprehended":"sum",
    "Transferred":"sum",
    "Discharged":"sum",
    "Backlog":"mean"
})

print(monthly_summary)

df["Month"] = df["Date"].dt.to_period("M")

monthly_summary = df.groupby("Month").agg({
    "Apprehended":"sum",
    "Transferred":"sum",
    "Discharged":"sum",
    "Backlog":"mean"
})

print(monthly_summary)


df["Bottleneck_Flag"] = np.where(
    df["Net_Accumulation"] > 0,
    "Critical",
    "Normal"
)

print(df["Bottleneck_Flag"].value_counts())

print(df.loc[df["Backlog"].idxmax()])
print(df.loc[df["Transfer_Efficiency"].idxmin()])
print(df.loc[df["Transfer_Efficiency"].idxmax()])
print(df.loc[df["Discharged"].idxmax()])


plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Apprehended"])
plt.title("Children Apprehended Over Time")
plt.xlabel("Date")
plt.ylabel("Apprehended")
plt.savefig(
    "images/01_apprehended_trend.png",
    bbox_inches="tight"
)
plt.show()

plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Transferred"])
plt.title("Children Transferred from CBP")
plt.xlabel("Date")
plt.ylabel("Transferred")
plt.savefig(
    "images/02_transfer_trend.png",
    bbox_inches="tight"
)
plt.show()

plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Discharged"])
plt.title("Children Discharged from HHS Care")
plt.xlabel("Date")
plt.ylabel("Discharged")
plt.savefig(
    "images/03_discharge_trend.png",
    bbox_inches="tight"
)
plt.show()

plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Backlog"])
plt.title("Backlog Trend")
plt.xlabel("Date")
plt.ylabel("Backlog")
plt.savefig(
    "images/04_backlog_trend.png",
    bbox_inches="tight"
)
plt.show()

plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Transfer_Efficiency"])
plt.title("Transfer Efficiency Trend")
plt.xlabel("Date")
plt.ylabel("Efficiency (%)")
plt.savefig(
    "images/05_transfer_efficiency_trend.png",
    bbox_inches="tight"
)
plt.show()

plt.figure(figsize=(12,5))
plt.plot(df["Date"], df["Discharged_Effectiveness"])
plt.title("Discharge Effectiveness Trend")
plt.xlabel("Date")
plt.ylabel("Effectiveness (%)")
plt.savefig(
    "images/06_discharge_effectiveness_trend.png",
    bbox_inches="tight"
)
plt.show()

monthly_summary[["Apprehended","Transferred","Discharged"]].plot(
    figsize=(12,5)
)
plt.title("Monthly Pipeline Flow")
plt.savefig(
    "images/07_monthly_pipeline_flow.png",
    bbox_inches="tight"
)
plt.show()


