import csv
import sqlite3

def create_table(cursor, table_name, columns):
    columns_str = ', '.join(columns)
    cursor.execute(f"CREATE TABLE IF NOT EXISTS {table_name} ({columns_str})")


def insert_data(cursor, table_name, columns, data):
    placeholders = ', '.join(['?' for _ in range(len(columns))])
    cursor.executemany(f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})", data)

def csv_to_sqlite(csv_file, db_file, table_name, columns):
    conn = sqlite3.connect(db_file)
    cursor = conn.cursor()

    create_table(cursor, table_name, columns)

    with open(csv_file, 'r', newline='', encoding='utf-8') as csvfile:
        csvreader = csv.reader(csvfile)
        next(csvreader)  # Skip header
        data = [row for row in csvreader]
        
    insert_data(cursor, table_name, columns, data)
    conn.commit()
    conn.close()

# Пример использования:
csv_file = 'fifa_players.csv'
db_file = 'fifa_players.db'
table_name = 'Players'
columns = ['name','full_name','birth_date','age','height_cm','weight_kgs','positions','nationality','overall_rating','potential','value_euro','wage_euro','preferred_foot','international_reputation1_5','weak_foot1_5','skill_moves1_5','body_type','release_clause_euro','national_team','national_rating','national_team_position','national_jersey_number','crossing','finishing','heading_accuracy','short_passing','volleys','dribbling','curve','freekick_accuracy','long_passing','ball_control','acceleration','sprint_speed','agility','reactions','balance','shot_power','jumping','stamina','strength','long_shots','aggression','interceptions','positioning','vision','penalties','composure','marking','standing_tackle','sliding_tackle']  # Замените на реальные названия столбцов из вашего CSV
csv_to_sqlite(csv_file, db_file, table_name, columns)