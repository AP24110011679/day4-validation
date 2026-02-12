roll_no = 679
data = [10, "python", 25, "loop", 45]
nums = []
words = []
num_count = 0
str_count = 0
for x in data:
    if x == "python" or x == "loop":
        words.append(x)
        str_count = str_count + 1
    else:
        nums.append(x)
        num_count = num_count + 1

last_digit = roll_no % 10

if last_digit % 2 == 0:
    temp = []
    for i in range(len(nums)-1, -1, -1):
        temp.append(nums[i])
    nums = temp
else:
    temp = []
    for i in range(len(words)-1, -1, -1):
        temp.append(words[i])
    words = temp
print("Numbers list:", nums)
print("Strings list:", words)
print("Total numbers:", num_count)
print("Total strings:", str_count)
