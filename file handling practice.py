with open ("myinfo.txt", "w") as file:
    file.write("Name:Harriet \n Age: 25")


with open("myinfo.txt", "r") as file:
    content= file.read()
    print(content)

with open("myinfo.txt", "a") as file:
    file.write("\n Hobby: dancing")

with open ("myinfo.txt", "r") as file:
    print(file.read())