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

# print_pattern()

def print_numbers():
    for i in range(1,21):
        print(i, end=" ")


def student_marks():
    mark = float(input('Enter your marks : '))
    print(f'Your marks are : {mark:.2f}')

# student_marks()

def print_pattern(n):
    for i in range(1, n+1):
        print((n - i) * ' ' + i * ' *' )



# print_pattern(5) 

def check_creds(name, password):
    username = 'paul'
    s_password = 'paulpaul'

    if name == username and password == s_password:
        return True

    return False

print(check_creds('paul', 'paulpaul'))