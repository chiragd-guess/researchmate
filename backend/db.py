import os   # import os module to access environment variables

import psycopg  # import psycopg module to connect to PostgreSQL database


def get_connection():   # define a function to get a database connection
    return psycopg.connect(os.environ["DATABASE_URL"])  # return a connection object using the DATABASE_URL environment variable