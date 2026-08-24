# Homework
# files,text.txt,csv
# exercise#1
students=[
    {"Nika":[90,85,100]},
    {"Ana":[95,100,98]},
    {"Luka":[70,80,75]}
]

def add_student(data_list,name,grades):
    data_list.append({name:grades})
    with open("text.txt","a",encoding="utf-8") as f:
        f.write(f"{name}:{grades}\n")

def show_students():
    print('All students from file:')
    with open("text.txt","r",encoding="utf-8") as f:
        print(f.read())

def calculate_average(grades):
    return sum(grades)/len(grades) if grades else 0

def find_best_student(data_list):
    best_name=''
    best_average=0
    for item in data_list:
        for name,grades in item.items():
            average=calculate_average(grades)
            if average>best_average:
                best_average=average
                best_name=name 
    return best_name,best_average

with open("text.txt","w",encoding="utf-8") as f:
    for item in students:
        for name,grades in item.items():
            f.write(f"{name}: {grades}\n")

add_student(students,"George",[88,92,95])
add_student(students,"Johny",[89,90,96])

show_students()
best_name,best_average=find_best_student(students)
print(f"Best student:{best_name} with average score {best_average}")
 

# Exercise#2

import csv

filename='products.csv'

elements=[
    {'Laptop':2500},
    {'Mouse':50},
    {'Keyboard':120},
    {'Monitor':700}
]

def init_file():
    with open(filename,'w',newline='',encoding='utf-8') as file:
        writer=csv.writer(file)
        writer.writerow(["Products","Price"])
        for item in elements:
            for name,price in item.items():
                writer.writerow([name,price])

def add_product():
    name=input('Enter element name please:').strip()

    try:
        price=float(input('enter price of the element:'))
    except ValueError:
        print("Error occurred! There must number ,not string!")
        return

    with open(filename,'a',newline='',encoding='utf-8') as file:
        writer=csv.writer(file)
        writer.writerow([name,price])
    print(f"Element {name} has been addied!")

def show_products():
    print("\n---List of products---")
    try:
        with open(filename,'r',encoding='utf-8') as file:
            reader=csv.reader(file)
            for row in reader:
                if row:
                    print(f"{row[0]}:{row[1]}")
    except FileNotFoundError:
        print('File is not found!')

def search_product():
    query=input('enter name for search please: ')
    found=False
    with open(filename,'r',encoding='utf-8') as file:
        reader=csv.reader(file)
        header=next(reader,None)
        for row in reader:
            if row and query in row[0].lower():
                print(f"Found:{row[0]}:{row[1]}")
                found=True
        if not found:
            print('Element is not found!')

def buy_product():
    name=input('enter element for purchase please: ').strip().lower()
    with open(filename,'r',encoding='utf-8') as file:
        rows=list(csv.reader(file))

    found=False
    for i in range(1,len(rows)):
        if rows[i] and rows[i][0].lower()==name:
            print(f"You have purchased {rows[i][0]} for {rows[i][1]}")
            found=True
            break
    if not found:
        print('There is no such element!')

def calculate_total():
    total=0
    with open(filename,'r',encoding='utf-8') as file:
        reader=csv.reader(file)
        header=next(reader,None)
        for row in reader:
            if row:
                total+=float(row[1])
    print(f"Total price of elements: {total}")

def main():
    init_file()
    while True:
        print("\n===Menu===")
        print("1.Add Product")
        print('2.Show Products')
        print("3.Search Products")
        print("4.Buy Products")
        print("5.Calculate total")
        print("6.Exit")

        choice=input("Enter between (1-6) please: ").strip()

        if choice=="1":
            add_product()
        elif choice=="2":
            show_products()
        elif choice=="3":
            search_product()
        elif choice=="4":
            buy_product()
        elif choice=="5":
            calculate_total()
        elif choice=="6":
            print("Programm Exit")
            break
        else:
            print("Choose in range (1-6) options please!")
main()

