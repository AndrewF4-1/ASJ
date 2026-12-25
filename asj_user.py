import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

admin = os.getenv("ADMIN")
root_ = os.getenv("ROOT_")
root_password = os.getenv("ROOT_PASSWORD")
db_name = os.getenv("DB_NAME")
user1 = os.getenv("USER1")
user1_password = os.getenv("USER1_PASSWORD")
try:
    conn = mysql.connector.connect( ##connect root user to server(localhost) to create a new user and grant privileges to the new user
        host = admin,#server
        user =root_,#admin_root
        password = root_password#root_password
    )
    print("Logged in successfully!")
    cursor = conn.cursor()
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`")#database name should use backticks, placeholders cannot be used for database and table names.
    cursor.execute("CREATE USER IF NOT EXISTS %s@'localhost' IDENTIFIED BY %s",(user1, user1_password)) #%s is the placeholder, @ connects with: if a database named ASJ_SCHEMA ever appears, let asj_user access it
    cursor.execute(f"GRANT SELECT, INSERT, UPDATE, DELETE ON `{db_name}`.* TO %s@'localhost'",(user1,)) # .* all tables in the database/ give privileges what command can be used except DROP,... from the command list, avoiding user delete the entire database by using DROP 
    cursor.execute("FLUSH PRIVILEGES")#after granting privileges, flush privileges to apply changes
    print(f"Success: User {user1} created and granted privileges on {db_name}.")
except mysql.connector.Error as err:
    print(f"Error: {err}")

## DO THEN
# function composition to put a function inside another function, to create a new user and grant privileges to the new user  
   





# ######
# import os
# import mysql.connector
# from dotenv import load_dotenv

# # Load environment variables from .env
# load_dotenv()

# host = os.getenv("DB_HOST")
# db_name = os.getenv("DB_NAME")
# admin_user = os.getenv("DB_ADMIN_USER")
# admin_pass = os.getenv("DB_ADMIN_PASSWORD")
# app_user = os.getenv("DB_USER")
# app_pass = os.getenv("DB_PASSWORD")

# try:
#     # 1. Connect as root/admin
#     conn = mysql.connector.connect(
#         host=host,
#         user=admin_user,
#         password=admin_pass
#     )
#     cursor = conn.cursor()

#     # 2. Ensure the target database exists
#     cursor.execute(f"CREATE DATABASE IF NOT EXISTS `{db_name}`;")

#     # 3. Create the dedicated user safely using parameterized values (%s)
#     cursor.execute(
#         "CREATE USER IF NOT EXISTS %s@'localhost' IDENTIFIED BY %s;",
#         (app_user, app_pass)
#     )

#     # 4. Grant privileges scoped strictly to your database
#     cursor.execute(
#         f"GRANT SELECT, INSERT, UPDATE, DELETE ON `{db_name}`.* TO %s@'localhost';", # give privileges what command can be used except DROP,... from the command list, avoiding user delete the entire database by using DROP
#         (app_user,)
#     )# If a database named ASJ_SCHEMA ever appears, let asj_user access it

#     # 5. Apply privilege changes
#     cursor.execute("FLUSH PRIVILEGES;")
#     print(f"Success: User '{app_user}' created and granted privileges on '{db_name}'.")

# except mysql.connector.Error as err:
#     print(f"Database Error: {err}")

# finally:
#     if 'conn' in locals() and conn.is_connected():
#         cursor.close()
#         conn.close()
# ###