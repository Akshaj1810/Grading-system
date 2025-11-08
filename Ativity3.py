print("enter marks obtained in 5 subjets")
markONE=int(input())
markTWO=int(input())
markTHREE=int(input())
markFOUR=int(input())
markFIVE=int(input())

tot=markONE+markTWO+markTHREE+markFOUR+markFIVE
avg=tot/5
print("your average is:",avg)

if avg>=91 or avg<=100:
    print("your grade is A1")
elif avg>=81 or avg<91:
    print('your grade is A2') 
elif avg>=71 or avg<81:
    print('your grade is B1')
elif avg>=61 or avg<71:
    print('your grade is B2')
elif avg>=51 or avg<61:
    print('your grade is C1')   
elif avg>=41 or avg<51:
    print("your grade is C2")  
elif avg>=31 or avg<41:
    print("your grade is D")
elif avg>=21 or avg<31:
    print("your grade is E1")
elif avg>=0 or avg<21:
    print("your grade is E2")
else:
    print("INVALID INPUT!!")    
