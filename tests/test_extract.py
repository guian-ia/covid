from src.extract import load_data

def test_load_data():
    df = load_data()
    assert len(df) > 0
