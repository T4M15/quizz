female = 0
male = 0
survived = 0
dead = 0
survivedf = 0
deadf = 0
class1 = 0
class2 = 0
class3 = 0

with open("titanic.txt", "r") as file1:
    for line in file1:
        data = line.strip().split(",")
        if data[4] == "female":
            female += 1
        elif data[4] == "male":
            male +=1
        if data[4] == "male" and line[1] == "1":
            survived +=1
        elif data[4] == "male" and line[1] == "0":
            dead +=1
        if data[4] == "female" and line[1] == "1":
            survivedf +=1
        elif data[4] == "female" and line[1] == "0":
            deadf +=1
        if data[2] == "1":
            class1 +=1
        elif data[2] == "2":
            class2 +=1
        elif data[2] == "3":
            class3 +=1



class123 = class1 + class2 + class3
cl1_pre = (class1 * 100) / class123
cl2_pre = (class2 * 100) / class123
cl3_pre = (class3 * 100) / class123



deadf_surf = survivedf + deadf
deadf_pre = (deadf * 100) / deadf_surf
surf_pre = (survivedf * 100 ) / deadf_surf

dead_sur = survived + dead
dead_pre = (dead * 100) / dead_sur
survive_pre = (survived * 100) / dead_sur
total = female + male
female_pre = (female * 100 ) / total
male_pre = (male * 100) / total

print(male)
print(male_pre)
print(female)
print(female_pre)
print(survived)
print(survive_pre)
print(dead)
print(dead_pre)
print(survivedf)
print(surf_pre)
print(deadf)
print(deadf_pre)
print(class1)
print(cl1_pre)
print(class2)
print(cl2_pre)
print(class3)
print(cl3_pre)

#1
#read mode
# write mode
# append mode
# read/writemode
# append/readmode
#2
#sheiqmneba faili
#3
#ucvlelia
#4
#key da value


