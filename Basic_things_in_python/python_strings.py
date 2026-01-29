single_quote = 'Hello'
double_quote = "World"
triple_quote = '''This is a
multi-line string'''

# Printing strings
print(single_quote)
print(double_quote)
print(triple_quote)

# String concatenation and repetition
greeting = single_quote + " " + double_quote
print("Concatenated:", greeting)

repeated = single_quote * 3
print("Repeated:", repeated)

# String indexing and slicing
sample = "Python"
print("First letter:", sample[0])
print("Last letter:", sample[-1])
print("Slice [1:4]:", sample[1:4])

# String methods
text = "  Data Science with Python  "
print("Lower:", text.lower())
print("Upper:", text.upper())
print("Stripped:", text.strip())
print("Replaced:", text.replace("Python", "AI"))
print("Length:", len(text))

# String formatting
name = "Alice"
score = 95
print(f"{name} scored {score}% in the exam.")

# Membership test
print("Data" in text)
print("Java" not in text)
