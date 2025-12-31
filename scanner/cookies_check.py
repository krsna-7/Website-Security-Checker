import requests

def check_cookies(url):
    r = requests.get(url)
    cookies = []

    for c in r.cookies:
        cookies.append({
            "name": c.name,
            "secure": c.secure,
            "httponly": c.has_nonstandard_attr("HttpOnly")
        })

    return cookies
