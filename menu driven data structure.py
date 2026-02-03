
while True:
    print('-----Main Menu------')
    
    print('1. List menu')
    print('2. dictionarie operations')
    print('3. sets operation')
    print('4. tuple operation')
    print('5. Exit')
    
    use = int(input("Please select one option: "))
    if use == 1:
        lis = []
        while True:
            print('----List Menu----\n 1. Add element\n 2. Remove element\n 3. Display List\n 4. Back to main menu')
            use1 = int(input("Please enter a number from the above:"))
            if use1 == 1:
                add = input("Please enter a element:")
                lis.append(add)
            elif use1 == 2:
                rem = input("Please choose a element to remove:")
                lis.remove(rem)
            elif use1 == 3:
                print(lis)
            elif use1 == 4:
                print('Returning to main menu')
                break
            
            
            
    #Dictionary
    elif use == 2:
        dic = {}
        while True:
            print('-----Dictinoary Menu-----\n 1. Add - key value pair\n 2. Delete Key\n 3. Display Dictionary\n 4. Back to main menu')
            use2 = int(input('Please enter an option above:'))
            if use2 == 1:
                key = input('input a key')
                value = input('input a value')
                dic[key] = value
            elif use2 == 2:
                dele = input("enter a key you would want to delete:")
                del dic[key]
            elif use2 == 3:
                print(dic)
            else:
                print('You have been returned to main menu')
                break
            
            
            
            
            
    #sets
    elif use == 3:
        se = set()
        while True:
            print('---- set operation---- \n 1. Add element \n 2. Remove element \n 3. Display set \n 4. Back to main menu')
            use3 = int(input('Please enter a choice from the above:'))
            if use3 == 1:
                ad1 = input("enter an element:")
                se.add(ad1)
            elif use3 == 2:
                rem1 =  input('Please enter a element to remove:')
                se.discard(rem1)
            elif use3 == 3:
                print(se)
            else:
                print('You habe been sent to main menu')
                break
    
    
    
    #Tupels
    elif use == 4:
        tup = ()
        while True:
            print('----nTupe operation---- \n 1. Create tupel \n 2. Display tuple \n 3. Count element \n 4. back to main menu')
            use4 = int(input('enter an option from the above"'))
            if use4 == 1:
                elem = input('Enter the elements seperated by spaces:')
                tup = tuple(elem.split())
            elif use4 == 2:
                print(tup)
            elif use4 == 3:
                print(len(tup))
            else:
                print("you have been taken back to main menu")
                break
            
            
                
                
            
        
            
                
                
    
