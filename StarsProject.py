

for j in range(1,4):
   
   for x in range(1,4):
       
       print('*',end = '')
   print(' ')
 

print('')
for i in range(1,4):

    for j in range(1,4):
        if i == 2 and  j == 2:
            print(' ', end = '')

        else:
            print('*', end = '')
        

        

    print(' ')


print('')
for i in range(1,4):
    for j in range(1,4):
        if i == 1 and j == 2:
            print(' ', end = '')

        elif i == 2:
            if j == 1:
                print(' ', end = '')
            if j == 3:
                print(' ', end = '')
            if j == 2:
                print('*', end = '')
        
        elif i == 3 and j == 2:
            print(' ', end = '')

        else:
            print('*', end = '')
    print('')        

        
        
    
    

    


    