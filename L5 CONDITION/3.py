#wap program to print grade by input a name by user
m=input("enter marks:")
if(m>='90'):
    grade=("A")
elif(m>='80'and m<'90'):
    grade=("B")    
elif(m>='70'and m<'80'):
    grade=("C")    
elif(m<'70'):
    grade=("D")
else:
    grade=("F")    
print("grade of student:",grade)
