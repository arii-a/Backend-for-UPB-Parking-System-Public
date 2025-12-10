import psycopg2
import sys

username = "postgres"
password = "1234567890"
host = "localhost"
port = "5432"
database = "parqueo_upb"

DATABASE_URL = f"postgresql://{username}:{password}@{host}:{port}/{database}"
