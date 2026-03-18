# -*- coding: utf-8 -*-
"""
Created on Mon Mar 16 18:05:37 2026

@author: pavitra
"""

'Case Study Assignment'

# Loyalty Points Analysis

import pandas as pd
import numpy as np


#  Loading the datasets

gameplay = pd.read_csv(r"C:\Users\pavitra\Downloads\Analytics Position Case Study - User Gameplay data.csv")
gameplay.head(10)
gameplay.dtypes
gameplay.isnull().sum()
gameplay.shape
gameplay.duplicated().sum()
gameplay.drop_duplicates(inplace=True)
gameplay.columns

deposit = pd.read_csv(r"C:\Users\pavitra\Downloads\Analytics Position Case Study - Deposit Data.csv")
deposit.head(10)
deposit.dtypes
deposit.isnull().sum()
deposit.shape
deposit.duplicated().sum()
deposit.drop_duplicates(inplace=True)
deposit.columns


withdrawal = pd.read_csv(r"C:\Users\pavitra\Downloads\Analytics Position Case Study - Withdrawal Data.csv")
withdrawal.head(10)
withdrawal.dtypes
withdrawal.isnull().sum()
withdrawal.shape
withdrawal.duplicated().sum()
withdrawal.columns




#  Converting datetime column

gameplay['Datetime'] = pd.to_datetime(gameplay['Datetime'], errors='coerce')
gameplay.dtypes
deposit['Datetime'] = pd.to_datetime(deposit['Datetime'], errors='coerce')
deposit.dtypes
withdrawal['Datetime'] = pd.to_datetime(withdrawal['Datetime'], errors='coerce')
withdrawal.dtypes


# Convert Column names to Lowercase

gameplay.columns = gameplay.columns.str.lower().str.replace(" ", "_")
gameplay.columns
deposit.columns = deposit.columns.str.lower().str.replace(" ", "_")
deposit.columns
withdrawal.columns = withdrawal.columns.str.lower().str.replace(" ", "_")
withdrawal.columns



#  Creating date and hour

gameplay['date'] = gameplay['datetime'].dt.date
gameplay['hour'] = gameplay['datetime'].dt.hour

deposit['date'] = deposit['datetime'].dt.date
deposit['hour'] = deposit['datetime'].dt.hour

withdrawal['date'] = withdrawal['datetime'].dt.date
withdrawal['hour'] = withdrawal['datetime'].dt.hour




# 4. Creating Slot Column (S1 = 12AM - 12PM & S2 = 12PM - 12AM)


def get_slot(hour):
    if hour < 12:
        return "S1"
    else:
        return "S2"

gameplay['slot'] = gameplay['hour'].apply(get_slot)
deposit['slot'] = deposit['hour'].apply(get_slot)
withdrawal['slot'] = withdrawal['hour'].apply(get_slot)



#  Aggregate Gameplay Data


gameplay_summary = gameplay.groupby(['user_id','date','slot']).agg(
    games_played=('games_played','sum')
).reset_index()
print(gameplay_summary)


#  Aggregate Deposit Data


deposit_summary = deposit.groupby(['user_id','date','slot']).agg(
    deposit_amount=('amount','sum'),
    deposit_count=('amount','count')
).reset_index()
print(deposit_summary)


# 6. Aggregate Withdrawal Data


withdrawal_summary = withdrawal.groupby(['user_id','date','slot']).agg(
    withdrawal_amount=('amount','sum'),
    withdrawal_count=('amount','count')
).reset_index()
print(withdrawal_summary)




# Merge all datasets

data = deposit_summary.merge(withdrawal_summary, on=['user_id','date','slot'], how='outer')

data = data.merge(gameplay_summary, on=['user_id','date','slot'], how='outer')

data = data.fillna(0)
data.columns


"Part A - Calculating loyalty points"
	
#  Loyalty Points Calculation


data['loyalty_points'] = (
    0.01 * data['deposit_amount'] +
    0.005 * data['withdrawal_amount'] +
    0.001 * np.maximum(data['deposit_count'] - data['withdrawal_count'],0) +
    0.2 * data['games_played']
)
print(data['loyalty_points'])



" 1. Playerwise loyalty points for specific slots "
																																							
data[(data['date']=="2022-10-02") & (data['slot']=="S1")]
data[(data['date']=="2022-10-16") & (data['slot']=="S2")]
data[(data['date']=="2022-10-18") & (data['slot']=="S1")]
data[(data['date']=="2022-10-26") & (data['slot']=="S2")]




" 2. Monthly Loyalty Ranking "

monthly_loyalty = data.groupby('user_id').agg(
    total_loyalty_points=('loyalty_points','sum'),
    total_games=('games_played','sum')
).reset_index()
print(monthly_loyalty)


" Ranking players "

monthly_loyalty = monthly_loyalty.sort_values(
    ['total_loyalty_points','total_games'],
    ascending=False
)
print(monthly_loyalty)
monthly_loyalty['rank'] = range(1,len(monthly_loyalty)+1)





" 3.Average Deposit Amount "

average_deposit = deposit['amount'].mean()
print("Average Deposit Amount:", average_deposit)


" 4. Average Deposit per User "

avg_deposit_per_user = deposit.groupby('user_id')['amount'].sum().mean()
print("Average Deposit Per User:", avg_deposit_per_user)


" 5. Average Games per User"

avg_games_per_user = gameplay.groupby('user_id')['games_played'].sum().mean()
print("Average Games Played Per User:", avg_games_per_user)


print("\nTop 10 Players by Loyalty Points:")
print(monthly_loyalty.head(10))



# PART B – Bonus Distribution


" 1.Top 50 Players "

top50 = monthly_loyalty.head(50).copy()
print(top50)

total_points = top50['total_loyalty_points'].sum()
print(total_points)

top50['bonus'] = (top50['total_loyalty_points'] / total_points) * 50000
print(top50.head())




# Part C 
" Would you say the loyalty point formula is fair or unfair? "

print("The loyalty point formula is partly fair as it helps in identifying high-value users\
and rewards users who contribute more to platform through deposits and gameplay.\
It also supports fair bonus distribution based on performance. However, the formula is\
slightly biased towards users who deposit higher amounts, as they can gain more\
points compared to users who mainly play games. Also, withdrawal activity is rewarded,\
which does not directly benefit the platform.")



" Can you suggest any way to make the loyalty point formula more robust? " 

print("To make the formula more robust, more importance can be given to gameplay activity,\
especially for users who play frequently but deposit less. Additionally, withdrawal\
contribution can be reduced or removed, and extra rewards can be given to consistent\
users to increase engagement. This will help in converting active players into paying\
users and also ensure better retention of top users through a more balanced system.")







