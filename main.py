# Flask ki basic library import hoti hai
# ye Flask app aur request/response ka kaam karti hai
from flask import Flask, render_template, request

# GitHub API se data lane wale functions import kiye gaye hain
# ye user aur uske repositories fetch karte hain
from app.api import get_user, get_repos

# Database ke functions import kiye gaye hain
# ye user ko save karte aur saved users ko dikhate hain
from db_core import init_db, save_user, save_repos, get_saved_users

# Stats aur formatting ke functions import kiye gaye hain
# ye language percentage, stars aur forks calculate karte hain
from app.calc import calc_language_stats, calc_engagement, prepare_repo_data


# Flask app banayi jati hai
# yahan template folder bhi bataya jata hai jahan HTML file rakhi hai
app = Flask(__name__, template_folder="app/templates")


# ye route homepage par kaam karti hai
# GET: page open hone par
# POST: form submit hone par
@app.route("/", methods=["GET", "POST"])


# ye function homepage ka backend logic handle karti hai
# yahan user input, API call, DB save aur HTML response sab hota hai
def home():
    # user ka data abhi empty rakha jata hai
    # agar user mil jaye to yahan store hoga
    usr = None

    # repositories ki list abhi khali rakhi jati hai
    # user milne par yahan repo data aa jayega
    rep = []

    # total stars aur total forks ki shuruaati value 0 rakhi jati hai
    st_stars = 0
    st_forks = 0

    # language stats ka dictionary shuruaat mein khali hota hai
    l_stat = {}

    # error message bhi shuruaat mein None rakhi jati hai
    err = None

    # agar user ne form submit kiya hai to ye block chalta hai
    if request.method == "POST":
        # form se username nikaala jata hai
        # ye input user ne dashboard par likha hota hai
        u_name = request.form.get("username")

        # GitHub API se user ka profile fetch kiya jata hai
        # agar user mila to data return hoga, warna None
        usr = get_user(u_name)

        # agar user mil gaya hai to repos bhi fetch karenge
        if usr:
            # GitHub API se us user ke repositories laaye jate hain
            rep = get_repos(u_name)

            # user ko database mein save kiya jata hai
            # agar user pehle se hai to followers update ho jate hain
            u_id = save_user(usr["login"], usr["followers"])

            # repo data ko DB ke liye ready format mein convert kiya jata hai
            r_dat = prepare_repo_data(u_id, rep)

            # repo data ko database mein save karne ka call kiya jata hai
            save_repos(u_id, r_dat)

            # total stars aur total forks calculate kiye jate hain
            st_stars, st_forks = calc_engagement(rep)

            # language ka percentage calculate kiya jata hai
            l_stat = calc_language_stats(rep)
        else:
            # agar user nahi mila to error message set hoti hai
            err = "GitHub user nahi mila. Spelling check karein."

    # saved users ko database se nikaal kar laaya jata hai
    s_usr = get_saved_users()

    # HTML page par result bheje jate hain
    # yahan user, repos, stats aur saved list sab pass hota hai
    return render_template(
        "dashboard.html",
        user=usr,
        stars=st_stars,
        forks=st_forks,
        langs=l_stat,
        saved=s_usr,
        error=err,
        repos=rep,
    )


# ye block sirf tab chalta hai jab file directly run ho
# agar ye file import ki jaye to ye block nahi chalega
if __name__ == "__main__":
    # database ko pehle setup kiya jata hai
    # table banegi agar maujood nahi hai
    init_db()

    # Flask server start hota hai
    # debug=True se code change hone par server auto reload hota hai
    app.run(debug=True)