# requests library import ki gayi hai
# ye library HTTP requests bhejne ke liye use hoti hai
import requests

# GitHub API ka base URL
# ye URL GitHub ke data fetch karne ke liye base address hai
BASE_URL = "https://api.github.com"


# user ka profile fetch karta hai
# ye function GitHub se ek specific user ka data laata hai
def get_user(username):
    # user ka full URL banaya jata hai
    # is URL par GitHub user ka profile data milega
    url = f"{BASE_URL}/users/{username}"

    # request ko try mein rakha jata hai
    # agar error aaye to hum handle kar sakte hain
    try:
        # GitHub se GET request bheji jati hai
        # timeout=10 ka matlab 10 seconds ke andar response aana chahiye
        response = requests.get(url, timeout=10)

        # agar error ho to exception raise ho jaye
        # is se 404 ya 500 jaisi problems pakri ja sakti hain
        response.raise_for_status()

        # response ko JSON mein return karte hain
        # GitHub ka data Python dictionary/list mein milta hai
        return response.json()

    # agar request fail ho to error handle hota hai
    # ye block network ya API problem ko pakadta hai
    except requests.exceptions.RequestException as e:
        # error print hota hai
        # is se developer ko samajh aata hai kya mushkil aayi
        print(f"Error fetching user: {e}")

        # error par None return hota hai
        # is se calling code samajh sakta hai ke user data nahi mila
        return None


# user ke repositories fetch karta hai
# ye function us user ke sab repos laata hai
def get_repos(username):
    # repos ka URL banaya jata hai
    # per_page=100 ka matlab ek baar mein 100 repos le lo
    url = f"{BASE_URL}/users/{username}/repos?per_page=100"

    # request ko try mein rakha jata hai
    # is se error ko control mein rakha jata hai
    try:
        # GitHub se repos ki request bheji jati hai
        # ye user ke sab repositories ka data laata hai
        response = requests.get(url, timeout=10)

        # agar error ho to exception raise ho jaye
        # agar API response galat ho to fail kar diya jata hai
        response.raise_for_status()

        # repo data JSON mein return hota hai
        # har repo ki details ek dictionary ki tarah milti hain
        return response.json()

    # agar request fail ho to error handle hota hai
    # agar network band ho to ye block chal jata hai
    except requests.exceptions.RequestException as e:
        # error print hota hai
        # is se debugging easy hoti hai
        print(f"Error fetching repos: {e}")

        # error par empty list return hoti hai
        # is se code ko safe result milta hai
        return []