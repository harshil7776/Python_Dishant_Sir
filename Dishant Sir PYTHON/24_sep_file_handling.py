"""
with open("constant.txt","w") as file :
    with open("Vowels.txt","w") as file1 :
        s = input("Enter the string : ")
        for i in s : 
            if i in "aeiouAEIOU":
                file1.write(i)
            else :
                file.write(i)    
    """

n = input("Enter the string : ")
print(n)
for i in n :
    if i in "aeiouAEIOU" :
        with open("Vowel2.txt","a") as file:
            file.write(i)
    else :
        with open("Consonant2.txt","a") as file :
            file.write(i)

