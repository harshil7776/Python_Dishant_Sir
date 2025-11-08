while True :
    print("1.FRUITS")
    print("2.VEGETABLES")
    print("3.Exit..")
    choice =int(input("enter the choice : "))
    match choice :
        case 1 :
            print("1.APPLE rs :100")
            print("2.KIWI rs :150")
            print("3.ORANGE rs :90")
            subchoice =int(input("enter the subchoice : "))
            match subchoice:
                case 1:
                    print("you selected apple ")
                    qty =int(input("enter the quantity : "))
                    Total=100*qty
                case 2 :
                    print("you selected kiwi ")
                    qty =int(input("enter the quantity : "))
                    Total=150*qty
                case 3 :
                    print("you selected orange ")
                    qty =int(input("enter the quantity : "))
                    Total=90*qty

        case 2:
            print("1.POTATOES rs :60")
            print("2.TOMATO rs :40")
            print("3.METHI rs :10")
            subchoice =int(input("enter the subchoice : "))
            match subchoice:
                case 1:
                    print("you selected potatoes ")
                    qty =int(input("enter the quantity : "))
                    total=60*qty

                case 2 :
                    print("you selected tomato ")
                    qty =int(input("enter the quantity : "))
                    total=40*qty

                case 3 :
                    print("you selected methi ")
                    qty =int(input("enter the quantity : "))
                    total=10*qty

        case 3:
            print("Total Bill : ",total+Total)
            break
            