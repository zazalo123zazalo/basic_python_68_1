#
# functions 
# 
def myFullName(firstName="Unknown", lastName="Folder"):
    return firstName + " " + lastName  

print(myFullName("Tanjiro", "Kamado"))
print(myFullName(firstName="loid"))
print(myFullName())
print(myFullName(lastName="Smith"))
print(myFullName("Alice", "forger"))

def redPotion(Hp):
    return Hp + 50
def bluePotion(Mp):
    return Mp + 30  

current_Hp = 70
print("Current Hp:", current_Hp)
current_Hp = redPotion(current_Hp)
print("After using Red Potion, Hp:", current_Hp)

current_Mp = 40
print("Current Mp:", current_Mp)
current_Mp = bluePotion(current_Mp)
print("After using Blue Potion, Mp:", current_Mp)