print("=============================")
print("First Post")
print("Welcome here")
print("=============================")

username = "JingYong"
bio = "23"
followers = 100

print("username: ", username)
print("bio: ", bio)
print("followers: ", followers)
followers += 100
print("followers: ", followers)
followers -= 100
print("followers: ", followers)
followers += 20
print("followers: ", followers)

Username = str(input("Enter username: "))
Age = int(input("Enter age: "))
Category = str(input("Enter category: "))


print("=========================")
print("Instagram Profile")
print("username: ", Username)
print("age: ", Age)
print("category: ", Category)

if Age >= 20 and Category == "fun":
    print("you are a fun young adult")
