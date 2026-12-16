def count_vowels(string):
    count=0
    for x in string:
        if x in "aeiou":
            count+=1
    return count
print(count_vowels("education"))