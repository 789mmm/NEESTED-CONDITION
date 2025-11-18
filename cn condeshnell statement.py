medical_conditions = input("do you have a madical conditions y or N: ")
if medical_conditions == "y"or medical_conditions == "Y":
    print("yes you are allowed in the exame")
else: 
    addendence = int(input("what is your addendence: "))
    if addendence >= 75:
        print("yes you are allowed in the exame")
    else:
        print("no you are not allowed in the exame")
    
