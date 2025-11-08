"""
task  :5 

ask user to enter the  3  subjects  marks  and  calculate percentage and  given grade. 

percentage    grade 
90             A+ 
80 -90         A 
70 -80         B+ 
60 -70         B 
50 -60         C+ 
40 -50         C
below 40       fail
"""
"""
m1=int(input("enter the phy marks : "))
m2=int(input("enter the chem marks : "))
m3=int(input("enter the maths marks : "))

total = m1+m2+m3

avg = total / 3

print("total : ")
print("average : ")

if avg>=90 :
    print("A+")
elif avg>=80 and avg<=90 :
    print("A")
elif avg>=70 and avg<=80 :
    print("B+")
elif avg>=60 and avg<=70 :
    print("B")
elif avg>=50 and avg<=60 :
    print("C+")
elif avg>=40 and avg<=50 :
    print("C")
else :
    print("Fail")
    """
"""
=========================================================================================
"""
"""
task :
Write a C program to input electricity unit charges and calculate total electricity bill according to the given condition:
For first 50 units Rs. 0.50/unit
For next 100 units Rs. 0.75/unit
For next 100 units Rs. 1.20/unit
For unit above 250 Rs. 1.50/unit
An additional surcharge of 20% is added to the bil
"""

Unit=int(input("enter the total Unit : "))

if Unit <=50 :
    bill = Unit * 0.50
    surcharge = bill * 0.20
    total_bill = bill + surcharge
    print("Total Bill : ",total_bill)
elif Unit >=51 and Unit <=150 :
    bill = 25 + (Unit - 50) * 0.75
    surcharge = bill * 0.20
    total_bill = bill + surcharge
    print("Total Bill : ",total_bill)
elif Unit >=151 and Unit <= 250 :
    bill = 100 + (Unit -150) * 1.20
    surcharge = bill * 0.20
    total_bill = bill + surcharge
    print("Total Bill : ",total_bill)
else :
    bill = 220 + (Unit - 250) * 1.50
    surcharge = bill * 0.20
    total_bill = bill + surcharge

    print("Total Bill : ",total_bill)



