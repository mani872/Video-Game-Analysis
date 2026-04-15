

import pandas as pd
import sqlite3

print("Starting SQLite Setup...\n")



file_path = r"D:\Video Game Project\merged_data.csv"
df = pd.read_csv(file_path)

print(" Merged dataset loaded")



db_path = r"D:\Video Game Project\video_game.db"
conn = sqlite3.connect(db_path)

print(" SQLite database created")



df.to_sql(
    name="game_data",
    con=conn,
    if_exists="replace",
    index=False
)

print("Data successfully stored in SQLite!")



query = "SELECT * FROM game_data LIMIT 5"
preview = pd.read_sql(query, conn)

print("\n Sample Data from Database:")
print(preview)

# Close connection
conn.close()


print("\n STEP 3 COMPLETED SUCCESSFULLY ")