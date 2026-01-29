import sys

print(type(sys.argv))
print("The Command Line Arguments are:")

for i in sys.argv:
    print(i)

# Word Count
if len(sys.argv) > 1:
    total_words = 0
    for arg in sys.argv[1:]:
        total_words += len(arg.split())
    print("Total number of words:", total_words)
else:
    print("No command line arguments provided.")
