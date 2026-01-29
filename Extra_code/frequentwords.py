count = 0
word = ""
maxCount = 0
words = []

# 🔹 Take file name from user
filename = input("Enter the file name: ")

try:
    # Open the file
    file = open(filename, "r")

    # Read each line and process it
    for line in file:
        string = line.lower().replace(',', " ").replace('.', " ").split()
        for s in string:
            if s != "":
                words.append(s)

    file.close()

    # Find the most frequent word
    for i in range(len(words)):
        count = 0
        for j in range(len(words)):
            if words[i] == words[j]:
                count += 1
        if count > maxCount:
            maxCount = count
            word = words[i]

    print("Most Frequent Word is:", word)
    print("Frequency:", maxCount)

except FileNotFoundError:
    print("Error: File not found. Please check the file name and try again.")
