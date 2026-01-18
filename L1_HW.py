print("Hello! My Name is I.A.I! What is your name?")

name = input()

print("Nice to meet you " , name, "How was your day today?(Good/Mediocre/Bad)")

feelings = input()

if feelings == "Good":
    print("That's great to hear! My day has been great as well! What are your hobbies?")
    hobbies = input()
    print("Those are some interesting hobbies!")
elif feelings == "Mediocre":
    print("That's sad to hear, is there anything I can do make your day better? Unfortunately, I can't speak any longer due to my limitations in my intelligence as of now. Goodbye!")
else:
    print("That's horrible! I guess it's hard to talk about things with people.")
    print("Goodbye, I hope your day gets better")
print("TERMINATING SESSION...")

