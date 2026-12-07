import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

def get_engine():
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")

    return create_engine(
        f"postgresql://{user}:{password}@{host}:{port}/{db}"
    )
    
COLUMNS = ["date", "price", "volume", "market_cap",
           "daily_return", "rolling_mean_7", "volatility_7"]


def save_to_db(df, engine):
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS bitcoin_market (
                date TIMESTAMP PRIMARY KEY,
                price DOUBLE PRECISION,
                volume DOUBLE PRECISION,
                market_cap DOUBLE PRECISION,
                daily_return DOUBLE PRECISION,
                rolling_mean_7 DOUBLE PRECISION,
                volatility_7 DOUBLE PRECISION
            )
        """))
        records = df[COLUMNS].astype(object).where(df[COLUMNS].notna(), None).to_dict("records")
        updates = ", ".join(f"{c} = EXCLUDED.{c}" for c in COLUMNS[1:])
        conn.execute(
            text(f"""
                INSERT INTO bitcoin_market ({", ".join(COLUMNS)})
                VALUES ({", ".join(":" + c for c in COLUMNS)})
                ON CONFLICT (date) DO UPDATE SET {updates}
            """),
            records,
        )
