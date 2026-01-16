# Write initial content to file
with open("krittish1.txt", "w") as f:
    f.write("hi i am krittish. future best developer.\nThis is second line.")

# Function to check for word in whole file
def check_for_word():
    word = input("Give the word: ")
    with open("krittish1.txt", "r") as f:
        data = f.read()
        if data.find(word) != -1:  # your style
            print("found")
        else:
            print("not found")

# Call the function
check_for_word()

# Function to check in which line the word is
def check_for_line():
    word = input("Give word: ")
    line_no = 1
    with open("krittish1.txt", "r") as f:
        data = f.readline()
        while data:  # loop till EOF
            if word in data:
                print(line_no)  # only line number
            line_no += 1
            data = f.readline()
        else:  # loop finished, word not found in any line
            # check if last line printed line_no, if not print "not found"
            # here we can only print "not found" if word never matched
            pass  # skip, as you don't want flag
    return -1

# Call the function
check_for_line()
