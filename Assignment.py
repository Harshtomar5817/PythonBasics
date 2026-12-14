1. 
a=int(input("Enter Your Grades:"))
if 100>a>=90:
    print("A")
elif 89>=a>=80:
    print("B")
elif 79>=a>=70:
    print("C") 
elif 69>=a>=60:
    print("D")
elif 0<a<=60:
    print("F")
else:
    print("Incorrect Value")



2.
f = open('abcd.txt', 'w')
data = f.write("Created a new file")
data = f.write("Next line")
print(data)
f.close()

3.
f = open('text.txt', 'r')
data = f.read()
print(data)


4.
grades={'Harsh':58,
        'Vaibhav':65,
        'Surya':73}

while True:
    entry=int(input("1.Add a entry\n2.Update an entry\n3.Print all grades : "))
    if(entry==1):
        n=int(input("No. of entries:"))
        for i in range(n):
            name = input("Name:")
            marks=int(input("Marks:"))
            grades[name]=marks

        print(grades)
    elif(entry==2):
        name1=input("Enter the name:")
        if name1 in grades:
            marks1=input("Enter the grades:")
            grades[name1]=marks1
            print(grades)
        else:
            print("No value matched")

    elif(entry==3):
        print(grades)

    else:
        print("Invalid")
