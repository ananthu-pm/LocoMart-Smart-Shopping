from database import select

print("--- Login Table (Shops) ---")
res = select("SELECT login_id, username, password, user_type FROM login")
for row in res:
    print(f"ID: {row['login_id']}, User: '{row['username']}', Pass: '{row['password']}', Type: '{row['user_type']}'")

print("\n--- Shops Table ---")
res = select("SELECT shop_id, login_id, shop_name, status FROM shops")
for row in res:
    print(f"Shop ID: {row['shop_id']}, Login ID: {row['login_id']}, Name: '{row['shop_name']}', Status: '{row['status']}'")
