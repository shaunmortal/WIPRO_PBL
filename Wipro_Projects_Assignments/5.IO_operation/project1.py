import string
filename = input("Enter file name: ")
with open(filename, "r") as file:
    lines = file.readlines()
line_count = len(lines)
if line_count == 12:
    meeting_time = "12 PM"
elif line_count == 24:
    meeting_time = "12 AM"
elif line_count > 12:
    meeting_time = str(line_count - 12) + " PM"
else:
    meeting_time = str(line_count) + " AM"
word_count = {}
for line in lines:
    line = line.translate(str.maketrans('', '', string.punctuation))
    words = line.lower().split()
    for word in words:
        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1
max_word = ""
max_count = 0
for word in word_count:
    if word_count[word] > max_count:
        max_count = word_count[word]
        max_word = word
print("Meeting time:", meeting_time)
print("Meeting place:", max_word.capitalize() + " Street")
