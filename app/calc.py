# ye function language ka percentage nikalta hai
# is se dashboard mein language breakdown dikhaya jata hai
def calc_language_stats(repos):
    # language ki counting ke liye empty dictionary
    lang_count = {}

    # har repo ko check karte hain
    for repo in repos:
        # repo ka language nikalte hain
        lang = repo.get("language")

        # agar language available hai to uski count badhate hain
        if lang:
            lang_count[lang] = lang_count.get(lang, 0) + 1

    # total languages ki count sum karte hain
    total = sum(lang_count.values())

    # agar kisi ka language nahi mila to empty result return karte hain
    if total == 0:
        return {}

    # har language ka percentage calculate karte hain
    # round(..., 2) se 2 decimal tak result aata hai
    return {
        lang: round((count / total) * 100, 2)
        for lang, count in sorted(lang_count.items(),
                                   key=lambda x: x[1], reverse=True)
    }

# ye function total stars aur total forks ka total nikalta hai
def calc_engagement(repos):
    # sab repos ke stars ko add karte hain
    total_stars = sum(r.get("stargazers_count", 0) for r in repos)

    # sab repos ke forks ko add karte hain
    total_forks = sum(r.get("forks_count", 0) for r in repos)

    # dono values return karte hain
    return total_stars, total_forks

# ye function repos ko database save karne ke liye ready karta hai
def prepare_repo_data(user_id, repos):
    # har repo ke liye ek tuple bana kar list return karte hain
    return [
        (
            user_id,                          # kis user ka repo hai
            r.get("name", ""),              # repo ka naam
            r.get("language", "Unknown"),  # repo ka language
            r.get("stargazers_count", 0)    # repo ke stars
        )
        for r in repos # kia horha is line mein, har repo ke liye upar wale tuple ko create karte hain
    ]