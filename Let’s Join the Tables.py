#Consider that you are part of the Data Analytics team of the Mavericks Cricket Team. A database is provided to you that consists of all the details and statistics of the team. For analyzing the data of the Player_Match table, perform the following tasks to see how different SQL Joins work:
import sqlite3
#1. Create a connection to the database and create a cursor object.
conn = sqlite3.connect('database.sqlite')
cursor = conn.cursor()
#2. Write a SQL query to perform an INNER JOIN between the Player_Match and Player
#   tables to retrieve the player name and their corresponding match details.
query_inner_join = '''SELECT Player.Player_Name, Player_Match.Match_ID, Player_Match.Role_Id
                        FROM Player_Match
                        INNER JOIN Player ON Player_Match.Player_ID = Player.Player_ID'''
cursor.execute(query_inner_join)
inner_join_results = cursor.fetchall()
print("INNER JOIN Results:")
for row in inner_join_results:
    print(row)
#3. Write a SQL query to perform a LEFT JOIN between the Player_Match and Player
#   tables to retrieve all player names and their corresponding match details, including those who did not play any matches.
query_left_join = '''SELECT Player.Player_Name, Player_Match.Match_ID, Player_Match.Role_Id
                        FROM Player
                        LEFT JOIN Player_Match ON Player.Player_ID = Player_Match.Player_ID'''
cursor.execute(query_left_join)
left_join_results = cursor.fetchall()
print("\nLEFT JOIN Results:")
for row in left_join_results:
    print(row)
#4. Write a SQL query to perform a RIGHT JOIN between the Player_Match and Player
#   tables to retrieve all match details and their corresponding player names, including those matches that do not have any players.
query_right_join = '''SELECT Player.Player_Name, Player_Match.Match_ID, Player_Match.Role_Id
                        FROM Player_Match
                        RIGHT JOIN Player ON Player_Match.Player_ID = Player.Player_ID'''
cursor.execute(query_right_join)
right_join_results = cursor.fetchall()
print("\nRIGHT JOIN Results:")
for row in right_join_results:
    print(row)
#5. Write a SQL query to perform a FULL OUTER JOIN between the Player_Match and Player
#   tables to retrieve all player names and match details, including those that do not have a corresponding match or player.
query_full_outer_join = '''SELECT Player.Player_Name, Player_Match.Match_ID, Player_Match.Role_Id
                        FROM Player
                        LEFT JOIN Player_Match ON Player.Player_ID = Player_Match.Player_ID
                        UNION
                        SELECT Player.Player_Name, Player_Match.Match_ID, Player_Match.Role_Id
                        FROM Player_Match
                        LEFT JOIN Player ON Player.Player_ID = Player_Match.Player_ID
                        WHERE Player.Player_ID IS NULL'''
cursor.execute(query_full_outer_join)
full_outer_join_results = cursor.fetchall()
print("\nFULL OUTER JOIN Results:")
for row in full_outer_join_results:
    print(row)
#6. Close the database connection.
conn.close()