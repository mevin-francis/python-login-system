import json

print('1. Sing up')
print('2. log in')

choice = int(input('enter your choice: '))

if choice == 1:



    print('sing up below')


    user_name = input('enter your user name: ')
    phone_number = input('enter your phone number: ')
    password = input('enter password: ')
    
    acco = {
        'username'  : user_name,
        'phonenumber' : phone_number,
        'password' : password
     
}
    
    #json call (w)
    with open("users.json","w") as f:
        json.dump(acco, f, indent = 4)
        
        
        
        print('account is saved')



    #log in 
elif choice == 2:
        print("log in below ")
        log_user_name = input('enter user name: ')
        log_phone_number =input('enter phone number: ')
        log_password =input('enter password: ')
                     #json call f (r)
        with open('users.json',"r") as f:
            saved_acc= json.load(f)
            if (log_user_name == saved_acc['username'] and log_phone_number == saved_acc ['phonenumber'] and log_password == saved_acc['password']):
                print('account found')
            else:
                print('account not found')
else:
      print("invalid")  


    