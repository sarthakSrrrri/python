class Node:

    __user_data = {}




    @classmethod
    def accountNumber(cls,seed:int):
        a = 84873
        c = 12345
        m = 2**32
        next_value = (a * seed + c) % m
        return 1000 + (next_value % 9000)
    


    @classmethod
    def createAccount(cls, name , mobile_number):

        for i in cls.__user_data:
            if cls.__user_data[i]["mobile number"] == mobile_number:
                return "Mobile number already exist"
        account_number = cls.accountNumber(mobile_number)
        balance = 0
        cls.__user_data[account_number] = {"name":name , "account number" :account_number ,"mobile number" : mobile_number , "balance" : balance }
        print("\nAccount create successfully\n")

        print(f"name : {name}")
        print(f"mobile number : {mobile_number}")
        print(f"account_number : {account_number}")
        print(f"balance : {balance}")
       




    @classmethod
    def addAmount(cls,account_number , amount):
        if amount > 0:
            cls.__user_data[account_number]["balance"] += amount
            balance = cls.__user_data[account_number]["balance"]
            print(f"\ncurrent balance {balance}")
        else:
            print("\namount should be greater than 0.\n")

    @classmethod
    def showBalance(cls,account_number):
        print(cls.__user_data[account_number]["balance"])



    @classmethod
    def withdrawl(cls,account_number , amount):
        if  cls.__user_data[account_number]["balance"] < 0:
            print("funds are not avaliable")
        else:
            cls.__user_data[account_number]["balance"] -= amount
            print(f"\nWithdrawn {amount}. Current balance: {cls.__user_data[account_number]['balance']}")   

#    if closest_ele < sum and closest_ele > sum
            # 47 

#    sum = 47
#    arr =[3, 7, 12, 18, 21, 24, 27, 30]
#    target = 51



    @classmethod
    def find_data(cls, arr , target):
        size = len(arr)
        left = 0
        right = size - 1
        # closest_ele = 
        for i in range(0,size -1):
            current_ele = arr[i]
            while left < right:
                current_sum = arr[left] + arr[right] + current_ele
                if current_sum == target:
                    print(f"{arr[left]} and {arr[right]} and {current_ele}")
                    left = left + 1
                    right = right - 1
                    # return current_sum
                elif current_sum < target:
                    left = left + 1
                else:
                    right = right + 1
        pass







obj = Node()
obj1 = Node()
arr =[3, 7, 12, 18, 21, 24, 27, 30]
target = 51
obj1.find_data(arr ,  target)


while True:
    print("\n--- Nodeing Menu ---")
    print("1. Create Account\n2. Show Balance\n3. Deposit\n4. Withdraw\n5. Exit")
    choice = int(input("Choose an option: "))

    match choice:

        case 1:
            name = str(input("enter the name : "))
            mobile_number = int(input("\nenter the mobile number : "))
            obj.createAccount(name , mobile_number)

        case 2:
            account_number = int(input("\nenter the account number : "))
            obj.showBalance(account_number)


        case 3:
            account_number = int(input("\nenter the account number : "))
            amount = int(input("enter the amount"))
            obj.addAmount(account_number,amount)

        case 4:
            account_number = int(input("\nenter the account number : "))
            amount = int(input("enter the amount"))
            obj.withdrawl(account_number,amount)



