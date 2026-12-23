import pandas as pd
from collections import Counter


# 1. Total messages
def total_messages(df):
    return df.shape[0]


# 2. Total words
def total_words(df):
    return df['Message'].str.split().str.len().sum()


# 3. Total participants
def total_users(df):
    return df['Sender'].nunique()


# 4. Messages per participant
def sender_counts(df):
    return df['Sender'].value_counts()


# 5. Most active participant
def most_active(df):
    return sender_counts(df).idxmax()


# 6. Monthly activity
def monthly_activity(df):
    monthly = df.groupby(
        df['DateTime'].dt.to_period('M')
    ).size()

    monthly.index = monthly.index.to_timestamp()
    return monthly


# 7. Daily activity
def daily_activity(df):
    return df.resample('D', on='DateTime').size()


# 8. Activity heatmap
def activity_heatmap(df):
    df = df.copy()

    df['Weekday'] = df['DateTime'].dt.day_name()
    df['Hour'] = df['DateTime'].dt.hour

    heatmap = df.pivot_table(
        index='Weekday',
        columns='Hour',
        values='Message',
        aggfunc='count',
        fill_value=0
    )

    days = ['Monday', 'Tuesday', 'Wednesday',
            'Thursday', 'Friday', 'Saturday', 'Sunday']

    return heatmap.reindex(
        index=days,
        columns=range(24),
        fill_value=0
    )


# 9. Average reply time
def average_reply_time(df):
    df = df.sort_values('DateTime').copy()

    df['TimeGap'] = df['DateTime'].diff()

    replies = df.loc[
        df['Sender'] != df['Sender'].shift()
    ]

    return replies['TimeGap'].mean()


# 10. Longest conversation streak
def longest_streak(df):
    days = df['DateTime'].dt.normalize()
    days = days.drop_duplicates().sort_values()

    groups = (
        days.diff() != pd.Timedelta(days=1)
    ).cumsum()

    return days.groupby(groups).size().max()


# 11. Frequently used words
def frequent_words(df):
    words = ' '.join(df['Message']).lower().split()

    frequent = Counter(words).most_common(10)

    return pd.DataFrame(
        frequent,
        columns=['Word', 'Count']
    )