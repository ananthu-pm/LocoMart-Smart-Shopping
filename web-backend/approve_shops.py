from database import update

def approve_shops():
    print("Approving all pending shops...")
    q1 = "UPDATE login SET user_type='shop' WHERE user_type='pending'"
    count1 = update(q1)
    
    q2 = "UPDATE shops SET status='accept' WHERE status='pending'"
    count2 = update(q2)
    
    print(f"Update complete. {count1} logins updated, {count2} shop profiles approved.")

if __name__ == "__main__":
    approve_shops()
