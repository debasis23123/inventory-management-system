from inventoryerror import ItemError,ItemNotfoundError,UpdateError,MissingItemError,AllMissingError
def operation(*sagar):
    return sagar
item1=[]



item1.append(operation(1.,"kitkat",100))
item1.append(operation(2.,"Dairy milk",100))
item1.append(operation(3.,"Milk",25))
item1.append(operation(4.,"Bread",20))
item1.append(operation(5.,"Biscuit",45))
item1.append(operation(6.,"Cupcake",50))
print("Pid\t\tItem\t\t\tPrice")
for Pid,Item,Price in item1:
    print(Pid,"\t",Item,"\t\t",Price)
print("-"*50)
print(item1)

def add():
    a=input("enter item to add:")
    for i in item1:
        if i[1] == a:
            raise ItemError()

    pid=float(input("enter pid to add:"))
    price =input("enter price to add:")
    item1.append((pid,a,price))
    print("item added successfully")


def delete():
    item=input("enter item to delete:")
    for i in item1:
        if i[1]==item:
            item1.remove(i)
            print("item removed successfully")
            return

    raise ItemNotfoundError()


def update():
    item=input("enter item to update:")
    for index,i in enumerate(item1) :
        if i[1]==item:
            new_price=float(input("enter new price to update:"))
            item1[index]=(i[0],i[1],new_price)
            print("item updated successfully")
            return
    raise UpdateError()

def display():
    if not item1:
        raise MissingItemError()
    else:
        print("-"*50)
        print("ONLY ITEM")
        print("-"*50)
        for val in item1:
            print(val[1])

def displayall():
    if not item1:
        raise AllMissingError()
    else:
        print("-"*50)
        print("ALL ITEMS ")
        print("-"*50)
        for val in item1:
            print(val)

def exit():
    print("thank you for using inventory project")













