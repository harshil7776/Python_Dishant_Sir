"""
ask user to enter the salary  and calculate the gross salary . 

salary       HRA     DA 
<10000       20%     80% 
10000-20000  25%     85%
above 20000  30%     90%

gross salary  = salary  + HRA +DA 

hra = salary  * percent
da = salary  * percent

ex : salary =9000 
hra = salary * percent = 9000 *0.20 =1800 
da = salary  * percent = 9000 *0.80 =7200 
gross = salary  + hra +da =9000 + 1800 +7200 =18000
"""
a = int(input("enter the salary : "))

if a < 10000 :
    hra = a * 0.2
    da = a * 0.8
elif(a >= 10000 and a <= 20000) :
    hra = a * 0.25
    da = a * 0.85
else :
    hra = a * 0.3
    da = a * 0.9

gross = a  + hra + da
print("Gross Salary : ",gross)



    



