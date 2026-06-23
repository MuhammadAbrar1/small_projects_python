# what_length=(input("length: "))
# numbers_including=input("Include Numbers? ")
# special_charac_including=input("Do you want to add sepcial character? ")

# import random
# characters="abcdefghijklmnopqrstuvwxyz"
# char=characters[random.randint(0,(len(characters))-1)]
# numbers="0123456789"
# num=numbers[random.randint(0,(len(numbers))-1)]
# special_characters="!@#$%*_"
# sc=special_characters[random.randint(0,(len(special_characters))-1)]

# password=""
# for i in range(int(what_length)):

#     import random
#     characters="abcdefghijklmnopqrstuvwxyz"
#     char=characters[random.randint(0,(len(characters))-1)]
#     numbers="0123456789"
#     num=numbers[random.randint(0,(len(numbers))-1)]
#     special_characters="!@#$%*_"
#     sc=special_characters[random.randint(0,(len(special_characters))-1)]
#     if len(password)==int(what_length):
#         break
#     if numbers_including=="yes" and special_charac_including=="no":
#         password=password+num+char

#     elif numbers_including=="no" and special_charac_including=="yes":
#         password=password+char+sc
    
#     elif numbers_including=="yes" and special_charac_including=="yes":
#         password=password+num+sc+char
    
#     elif numbers_including=="no" and special_charac_including=="no":
#         password=password+char

# print(password)



what_length=(input("length: "))
numbers_including=input("Include Numbers? ")
special_charac_including=input("Do you want to add sepcial character? ")

import random
characters="abcdefghijklmnopqrstuvwxyz"
char=characters[random.randint(0,(len(characters))-1)]
numbers="0123456789"
num=numbers[random.randint(0,(len(numbers))-1)]
special_characters="!@#$%*_"
sc=special_characters[random.randint(0,(len(special_characters))-1)]

password=""
for i in range(int(what_length)):

    import random
    characters="abcdefghijklmnopqrstuvwxyz"
    char=characters[random.randint(0,(len(characters))-1)]
    numbers="0123456789"
    num=numbers[random.randint(0,(len(numbers))-1)]
    special_characters="!@#$%*_"
    sc=special_characters[random.randint(0,(len(special_characters))-1)]
    random_words=[sc,num,char]
    random_words2=[sc,char]
    if len(password)==int(what_length):
        break
    if numbers_including=="yes" and special_charac_including=="no":
        password=password+random_words[random.randint(1,(len(random_words)-1))]

    elif numbers_including=="no" and special_charac_including=="yes":
        password=password+random_words2[random.randint(0,(len(random_words2)-1))]
    
    elif numbers_including=="yes" and special_charac_including=="yes":
        password=password+random_words[random.randint(0,2)]
    
    elif numbers_including=="no" and special_charac_including=="no":
        password=password+char

print(password)