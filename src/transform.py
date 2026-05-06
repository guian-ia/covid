import pandas as pd

def clean_data(df):
    df['date'] = pd.to_datetime(df['date'])
    df = df[df['location'] != 'World']
    df = df[df['daily_vaccinations'].notna()]
    df = df[df['daily_vaccinations'] > 0]
    return df.drop_duplicates()
