from src.extract import load_data
from src.transform import clean_data

def main():
    df = load_data()
    df = clean_data(df)
    print(df.head())

if __name__ == '__main__':
    main()
