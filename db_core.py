# ye line SQLite library import karti hai
# is se hum database file ke saath kaam kar sakte hain
import sqlite3

# ye line OS library import karti hai
# is se hum file path banane ke liye "db/devstats.db" jaise path create kar sakte hain
import os

# ye line database file ka complete path define karti hai
# matlab: "db" folder ke andar "devstats.db" naam ki file hogi
# yahan se database ka location fixed hota hai
db_p = os.path.join("db", "devstats.db")


# ye function database ka connection open karti hai
# is se hum DB se connect hokar query run kar sakte hain
def get_c():
    # ye line SQL database se connection banati hai
    return sqlite3.connect(db_p)


# ye function DB ko pehle se ready karne ke liye use hoti hai
# agar table nahi hai to create kar deti hai
def init_db():
    # ye line connection open karti hai
    c = get_c()

    # ye line cursor banata hai
    # cursor se SQL commands execute hote hain
    cr = c.cursor()

    # ye line SQL query chalati hai
    # agar users table nahi hai to create kar de
    cr.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            login TEXT UNIQUE,
            followers INTEGER
        )
    ''')

    # ye line changes ko database mein save karti hai
    c.commit()

    # ye line connection band karti hai
    c.close()


# ye function user ko database mein save ya update karti hai
def save_user(lg, fol):
    # ye line DB connection open karti hai
    c = get_c()

    # ye line cursor banata hai
    cr = c.cursor()

    # ye line check karti hai ke ye user already exist karta hai ya nahi
    cr.execute("SELECT id FROM users WHERE login = ?", (lg,))

    # ye line result ka pehla row nikalta hai
    rw = cr.fetchone()

    # agar user already mila to update karna hai
    if rw:
        # ye line existing user ka id nikalta hai
        u_id = rw[0]

        # ye line followers count ko update karti hai
        cr.execute("UPDATE users SET followers = ? WHERE id = ?", (fol, u_id))
    else:
        # ye line naya user insert karti hai
        cr.execute("INSERT INTO users (login, followers) VALUES (?, ?)", (lg, fol))

        # ye line naya user ka id le aata hai
        u_id = cr.lastrowid

    # ye line changes ko save karti hai
    c.commit()

    # ye line connection band karti hai
    c.close()

    # ye line user ka id return karti hai
    return u_id


# ye function future mein repos ko DB mein save karne ke liye bana hai
# abhi is mein code nahi likha hai, is liye pass rakha hai
def save_repos(u_id, r_dat):
    # ye line abhi empty hai, matlab ye function abhi kaam nahi karta
    pass


# ye function saved users ko DB se nikal kar laata hai
def get_saved_users():
    # ye line DB connection open karti hai
    c = get_c()

    # ye line cursor banata hai
    cr = c.cursor()

    # ye line users ko followers ke hisaab se descending order mein select karti hai
    cr.execute("SELECT login, followers FROM users ORDER BY followers DESC")

    # ye line sab rows ko ek list mein le aata hai
    rws = cr.fetchall()

    # ye line connection band karti hai
    c.close()

    # ye line result return karte hain
    return rws