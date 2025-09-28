n=input("enter a string:")
vowel=0
consonants=0
for i in n:
    if i in 'aeiou':
        vowel+=1
    else:
        consonants+=1
print("number of vowels:",vowel)
print("number of consonants:",consonants)
