sentence = "Python is an interesting programming language"

print(len(sentence))
print(sentence[:10])
print(sentence[10:])
sentenceTwo = sentence.replace('interesting', 'powerful')
print(sentenceTwo)
print(sentenceTwo.upper())
print(sentenceTwo.lower())

name = input("What is your name? ")
surname = input("What is your surname? ")
age = input("What is your age? ")
city = input("What city do you live in? ")
favorite_language = input("What is your favorite language? ")
hobby = input("What is your hobby? ")

finalOutput = (
    "========== MY PROFILE ==========\n"
    f"\nName: {name} {surname}\n"
    f"\nAge: {age}\n"
    f"\nCity: {city}\n"
    f"\nFavorite programming language: {favorite_language}\n"
    f"\nHobby: {hobby}\n"
    "\n================================"
)

print(finalOutput)
