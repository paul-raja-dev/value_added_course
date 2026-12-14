def print_details():
    name = input('Enter your name : ')
    age = int(input('Enter your age : '))
    dept = input('Enter your department : ')
    college = input('Enter your college : ')

    print('Name : ', name)
    print('Age : ', age)
    print('Department : ', dept)
    print('College : ', college)


# print_details()

def print_pattern():
    # nums = [10, 20, 30]
    print(10, 20, 30, sep=' *** ')

print_pattern()

def print_numbers():
    for i in range(1,21):
        print(i, end=" ")


