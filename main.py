class customer:
    def __init__(self,farmer_name,location,mobile_number):
        self.farmer_name=farmer_name
        self.location=location
        self.mobile_number=mobile_number


class company:
    def __init__(self,name,prices):
        self.name=name
        self.prices=prices
    def show_prices(self) :
        print(self.prices)

     
class cart:
    def __init__(self,customer,company):
        self.customer=customer
        self.company=company        
        


print("welcome to SR exports.ltd")
farmer_name = input("enter your name : ")
location =input("enter your location : ")
mobile_number = input("enter your mobile number : ")
custom=customer(farmer_name,location,mobile_number)
print("1.VB_aqua 2.NK_aqua 3.sai_aqua 4.bhimavaram_aqua 5.devi_aqua")
selected_company=input("selecct one aqua to sell your crop:")

match selected_company:

    case "1":
       obj= company("VB_aqua",{'100c':260,'90c':270,'80c':280,'70c':300,'60c':320,'50c':350})
       obj.show_prices()
    case "2":
        obj=company("NK_aqua",{'100c':260,'90c':270,'80c':280,'70c':300,'60c':320,'50c':350})
        obj.show_prices()
    case "3":
        obj=company("sai_aqua",{'110c':250,'100c':260,'90c':270,'80c':280})
        obj.show_prices()
    case "4":
        obj=company("bhimavaram_aqua",{'100c':260,'90c':270,'80c':280,'70c':300,'60c':320,'50c':350})
        obj.show_prices()
    case "5":
        obj=company("devi_aqua",{'100c':270,'90c':280,'80c':290,'70c':300,'60c':320,'50c':350,'40c':370,'30':420,'25c':460,'20c':520})
        obj.show_prices()     
    case __:
        print("invalid choise: please choosefrom_the above omly ")
        
        
tons = input("How many tons do you want to sell? : ")


print("You want to sell", tons, "tons") 
print("thanks for choose SR aqua ")
print("our team will contact you shortly")