print("=======================================")
print("Welcome to the Python world of INF1103!")
print("This is a simple Python program.")
print("=======================================")

username = "Noobmaster69"
Bio = "Loves to play video games and code in Python."
follower = 1671

print("Username:", username)
print("Bio:", Bio)  
print("Followers:", follower)

follower == 1674

follower += 50
print ("Updated Followers  day1:", follower)

follower -= 20
print ("Updated Followers  day2:", follower)

follower -= 10
print ("Updated Followers  day3:", follower)

username = input("Enter your new username: ")
age = input("Enter your age: ")
category = input("Enter your category (e.g., gamer, coder, etc.): ")

print("=======================================")
print("Call of duty profile")
print("Username:", username)
print("Age:", age)
print("Category:", category)
print("=======================================")

if int(age) > 40 and category == "gamer":
    print("You are an experienced gamer!")