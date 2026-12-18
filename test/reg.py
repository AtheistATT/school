nick = input("Введите никнейм>>>")
name = input("Введите фамилию имя и класс>>")

with open("/home/atheist/school/test/data/hiden/lists/SOC.txt", 'a', encoding='utf-8') as file:
    file.write(nick + '\n')
with open("/home/atheist/school/test/data/hiden/SOC/list.txt", 'a', encoding='utf-8') as file:
    file.write(f"{nick} - {name}\n")

