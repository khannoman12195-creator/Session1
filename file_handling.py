file = open("notes.txt", "w")

file.write("Hello Noman!\n")
file.write("I am learning Python File Handling.")

file.close()


file = open("notes.txt", "r")

data = file.read()

print(data)

file.close()



file = open("notes.txt", "a")

file.write("\nI am learning GenAI.")

file.close()