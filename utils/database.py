"""Database module for handling MySQL connection and query operations
for Prr Discord Bot"""

# Importing libraries and modules
import mysql.connector
import utils.config as config


# Setup MySQL connection and return db and cursor
def mysql_setup() -> tuple:
    db = mysql.connector.connect(
        host=config.DB_HOST,
        user=config.DB_USER,
        passwd=config.DB_PASS,
        database=config.DB_NAME
    )

    # Create cursor to execute SQL queries
    cursor = db.cursor()

    return db, cursor


# One-time setup to create the database (run manually, not in production)
def create_db():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="yans"
    )

    cursor = db.cursor()
    cursor.execute("CREATE DATABASE Prr_Discord_Bot")
    print("Done")

    cursor.close()
    db.close()


# One-time setup to create the points table (run manually, not in production)
def create_table():
    db, cursor = mysql_setup()

    cursor.execute("""CREATE TABLE the_points (
                guild_id BIGINT NOT NULL, 
                user1_id BIGINT NOT NULL,
                user2_id BIGINT NOT NULL,
                points float NOT NULL,
                total_minutes int NOT NULL,
                Id int NOT NULL PRIMARY KEY AUTO_INCREMENT
                )""")

    print("Done")

    cursor.close()
    db.close()

    return


# One-time setup to create guild setting table (run manually, not in production)
def create_guild_setting():
    db, cursor = mysql_setup()

    cursor.execute("""CREATE TABLE guild_settings (
                guild_id BIGINT NOT NULL PRIMARY KEY, 
                log_channel_id BIGINT
                )""")

    print("Done")

    cursor.close()
    db.close()

    return



# Insert new pair row into database
def db_new_row(guild_id: int, user1_id: int, user2_id: int, points: float, total_minutes: int, level) -> None:
    db, cursor = mysql_setup()

    sql = "INSERT INTO the_points (guild_id, user1_id, user2_id, points, total_minutes, level) VALUES (%s, %s, %s, %s, %s, %s)"
    value = (guild_id, user1_id, user2_id, points, total_minutes, level)
    
    try:
        cursor.execute(sql, value)
        # Commit to save changes into database
        db.commit()
    except Exception as e:
        print(e)

    cursor.close()
    db.close()

    return


# Update existing pair row in database
def update_exist_db(user1_id: int, user2_id: int, sql_command: str) -> None:
    """Example of User1_id: 123456 | Example of user2_id: 123456 | 
    Example of sql_command: guild_id = 123456, points = 5, total_minutes = 50"""

    db, cursor = mysql_setup()

    sql = f"UPDATE the_points SET {sql_command} WHERE user1_id = {user1_id} AND user2_id = {user2_id}"

    cursor.execute(sql)
    # Commit to save changes into database
    db.commit()

    cursor.close()
    db.close()

    return


# Fetch data from database based on search target and parameter
def check_data(search_target: str, search_param: str) -> list[dict]:
    """Example of search_target: guild_id, points |
    Example of search_param: guild_id = 123456, AND user1_id = 123456"""

    db, _ = mysql_setup()
    cursor = db.cursor(dictionary=True)

    sql = f"SELECT {search_target} FROM the_points WHERE {search_param}"

    cursor.execute(sql)
    # Fetch all matching rows and return as list
    result = cursor.fetchall()

    cursor.close()
    db.close()

    return result


def get_guild_settings(guild_id):
    """Example of guild_id: 123456"""

    db, cursor = mysql_setup()
    sql = f"SELECT log_channel_id FROM guild_settings WHERE guild_id = {guild_id}"

    result = cursor.fetchall()
    cursor.close()
    db.close()

    return result


def update_guild_settings(sql_command, guild_id):
    """Example of guild_id: 123456 | 
    Example of sql_command: guild_id = 123456, log_channel_id = 123456"""

    db, cursor = mysql_setup()
    sql = f"UPDATE guild_settings SET {sql_command} WHERE guild_id = {guild_id}"
    cursor.execute(sql)

    # Commit to save changes into database
    db.commit()
    cursor.close()
    db.close()

    return