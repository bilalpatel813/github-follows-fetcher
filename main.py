import requests

username = input("enter you github username : ")

followers = f"https://api.github.com/users/{username}/followers?per_page=100&page=1"

following=f"https://api.github.com/users/{username}/following?per_page=100&page=1"

user_followed= requests.get(following).json()

user_follower = requests.get(followers).json()
print("following", len(user_followed))
print("follower", len(user_follower))

for user in user_followed:
        print("following :", user["login"])
for user in user_follower:
    print("follower :" , user["login"])
    
for user in user_followed:
    if user not in user_follower:
        print("not followed you back users : ", user['login'])