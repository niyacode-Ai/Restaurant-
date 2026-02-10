# PROJECT 2
#THIS IS AN ORDER SYSTEM OF JETTLE RESTURANT


nested={
    "item_dict" : {
       "noodles": 50.0,
       "manchurian": 120.0,
       "pizza": 200.0,
       "macaroni": 90.0
      },
    "item_dessert" :{
      "icecream": 30.0,
      "waffle" : 120.0,
      "pastry" : 60.0,
      "gulabjamun": 30.0
    },


    "item_colddrink": {
     "maza": 30.0,
     "mohito": 70.0,
     "sprite": 60.0,
     "pepsi": 45.0
    }
}
customer_order={}
def view_add(nested):
   global food,dessert,colddrink,food_q,dessert_q,colddrink_q 

   print("\n")

   print("Food item:")
   print(nested["item_dict"])
   food = input("please enter your choice for food:").strip().lower()
   if food in nested["item_dict"]:
     customer_order["food"]=[food]
   else :
       print("please check the menu and add meals according to it.......!!!")  
       return customer_order
   print("\n-----------------------------------------------------------------\n")

   print("Dessert item:") 
   print(nested['item_dessert'])
   dessert = input("please, enter your choice for dessert:").strip().lower()
   if dessert in nested["item_dessert"]:
       customer_order["dessert"]=[dessert]
   else :
       print("please check the menu and add dessert according to it.......!!!")  
       return customer_order
   
   print("\n-----------------------------------------------------------------\n")
    
   print("Cold drink item:")
   print(nested['item_colddrink'])
   colddrink= input("please enter your choice for drink:").strip().lower()
   if colddrink in nested["item_colddrink"]:
         customer_order["colddrink"]=[colddrink]
   else :
       print("please check the menu and add colddrink according to it.......!!!")  
       return customer_order

   print(f"{'='*10} YOUR ORDER {'='*10}")
   print(f"FOOD:\n{food}----------------------------------price:{nested['item_dict'][food]}")
   print(f"dessert:\n{dessert}---------------------------------price:{nested['item_dessert'][dessert]}")
   print(f"cold drink:\n{colddrink}-----------------------------------price:{nested['item_colddrink'][colddrink]}")

   print(f"\n {customer_order}\n")
   print("Add quantity:")
   food_q= int(input(f"{food}---------------------Quantity:"))
   colddrink_q= int(input(f"{colddrink}---------------------Quantity:"))
   dessert_q= int(input(f"{dessert}---------------------Quantity:"))


   print(customer_order)
   print("\n")


def modify(nested):
        global foodm, dessertm, colddrinkm, food_q,dessert_q,colddrink_q
        
        if not customer_order:
            print("please add your order to modify it.............")
            return
        
        print("\n")

        print("Food item:")
        print(nested["item_dict"])
        foodm = input("please enter your choice for food:").strip().lower()
        if foodm in nested["item_dict"]:
            customer_order["food"]=[foodm]
        else :
            print("please check the menu and add meal according to it.......!!!") 
            return customer_order 
        
        print("\n-----------------------------------------------------------------\n")

        print("Dessert item:")
        print(nested['item_dessert'])
        dessertm = input("please, enter your choice for dessert:").strip().lower()
        if dessertm in nested["item_dessert"]:
            customer_order["dessert"]=[dessertm]
        else :
            print("please check the menu and add dessert according to it.......!!!")
            return customer_order

        print("\n-----------------------------------------------------------------\n")

  
        print("Cold drink item:")
        print(nested['item_colddrink'])
        colddrinkm= input("please enter your choice for drink:").strip().lower()
        if colddrinkm in nested["item_colddrink"]:
             customer_order["colddrink"]=[colddrinkm]
        else :
            print("please check the menu and add cold drink according to it.......!!!")
            return customer_order
      
        print(f"\n {customer_order}\n")
        print("Add quantity:")
        food_q= int(input(f"{foodm}---------------------Quantity:"))
        colddrink_q= int(input(f"{colddrinkm}---------------------Quantity:"))
        dessert_q= int(input(f"{dessertm}---------------------Quantity:"))
      

   
        print("Now your order is like this 👇")
        print(f"{'='*10} YOUR ORDER {'='*10}")
        print("=============Your order==============")
        print(f"FOOD:\n{foodm}----------------------------------price:{nested['item_dict'][foodm]}")
        print(f"dessert:\n{dessertm}---------------------------------price:{nested['item_dessert'][dessertm]}")
        print(f"colddrink:\n{colddrinkm}-----------------------------------price:{nested['item_colddrink'][colddrinkm]}\n")
        
print(customer_order)
print("\n")

def bill_payment(customer_order, nested):
      
        if not customer_order:
            print("please add your order for bill payment!!.............")
            return
      
      
   
        print("\n=============Your order==============\n")
        print(customer_order)
        print(f"\n {'='*10}Your order with price{'='*10}\n")
        print(f"FOOD:\n{food}----------------------------------price:{nested['item_dict'][food]}")
        print(f"dessert:\n{dessert}---------------------------------price:{nested['item_dessert'][dessert]}")
        print(f"colddrink:\n{colddrink}-----------------------------------price:{nested['item_colddrink'][colddrink]}\n")
        print("\n")

        print(f"{"="*5}Subtotal/tax/tip{"="*5}\n")
        print(f"subtotal:{int(nested['item_dict'][food])*food_q+ int(nested['item_dessert'][dessert])*dessert_q +int(nested['item_colddrink'][colddrink])*colddrink_q}")
     
        subtotal = (int(nested['item_dict'][food])*food_q) + (int(nested['item_dessert'][dessert])*dessert_q) + (int(nested['item_colddrink'][colddrink])*colddrink_q)
        subtotal_tax= subtotal + subtotal*0.08

        print(f" tax rate(8%):{subtotal*0.08}")
        print(f"tip rate(15%): {subtotal_tax*0.15}")
        Total =(subtotal_tax*0.15) + subtotal_tax
        print(f"TOTAL BILL------------------------------------------------------------{Total}")
        print("\n")
        print("----------------Bill Payment-----------------\n")
    
        cash = input("From which source you want to pay the money(Cash/online payment/card): ").lower()
        if cash == "card" :
            print("----processing the payment----")
            pin=input("Please, Enter your pin number:")
            p = pin.replace(pin , "****")
            print(f"your pin number {p}")  
            print("please wait---------------------------------")
            print(f"Okay!you have successfully paid ${Total}")
            print("THANK YOU!!!!! PLEASE VISIT AGAIN ;)")  
        elif cash == "cash": print("please, pay on the counter!")
        elif cash == "online payment" : print("please scan this QR code!!")
        else : print("please, select a valid source for payment!!")
    
def modify_bill_payment(nested):  
      
        if not customer_order:
            print("please add your order for bill payment!!.............")
            return
    
        print("\n")

        print("=============Your order==============")
        print(customer_order)
        print(f"\n {'='*10}Your bill{'='*10}\n")  
        print(f"FOOD:\n{foodm}----------------------------------price:{nested['item_dict'][foodm]}")
        print(f"dessert:\n{dessertm}---------------------------------price:{nested['item_dessert'][dessertm]}")
        print(f"colddrink:\n{colddrinkm}-----------------------------------price:{nested['item_colddrink'][colddrinkm]}\n")
        print(f"your  is:{(int(nested['item_dict'][foodm])*food_q)+ (int(nested['item_dessert'][dessertm])*dessert_q) + (int(nested['item_colddrink'][colddrinkm])*colddrink_q)}")  
    
    
        subtotal = (int(nested['item_dict'][foodm])*food_q) + (int(nested['item_dessert'][dessertm])*dessert_q) + (int(nested['item_colddrink'][colddrinkm])*colddrink_q)
        subtotal_tax= subtotal + subtotal*0.08

        print(f"\n{"="*5}Subtotal/tax/tip{"="*5}\n")
        print(f" tax rate(8%):{subtotal*0.08}")
        print(f"tip rate(15%): {subtotal_tax*0.15}")
        Total =(subtotal_tax*0.15) + subtotal_tax
        print(f"TOTAL BILL------------------------------------------------------------{Total}")
        print("\n")
 
        cash = input("From which source you want to pay the money(Cash/online payment/card): ").lower()
        if cash == "card" :
           print("----processing the payment----")
           pin=input("Please, Enter your pin number:")
           p = pin.replace(pin , "****")
           print(f"your pin number {p}")  
           print("please wait---------------------------------")
           print(f"Okay!you have successfully paid ${Total}")
           print("THANK YOU!!!!! PLEASE VISIT AGAIN ;)") 

        elif cash == "cash": print("please, pay on the counter!")
        elif cash == "online payment" : print("please scan this QR code!!")
        else : print("please, select a valid source for payment!!")


def order_system():
    print(f"{'-'*10} WELCOME TO JETTLE{'-'*10}\n")

    while True:
        print(f"{'='*10}Take one{'='*10} ")
        print("1. view  menu and place order!")
        print("2.Modify order!")
        print("3.view bill and payment process!")
        print("4.Exit")
        print(f"{'='*30} ")

        take_one= input("choose the number betweeen 1 to 4:").strip()
        if take_one =='1':
            view_add(nested)
        elif take_one =='2':
            modify(nested)
        elif take_one=='3':
            two_way = input("Did u modify your order?(yes/no):").lower().strip()
            if two_way=="no":
             bill_payment(customer_order,nested)
             print("Thank you😊.....PLEASE WAIT,YOUR ORDER WILL ARRIVE AT YOU SOON👌")
             break
            elif two_way=="yes":
             modify_bill_payment(nested) 
             print("Thank you😊.....PLEASE WAIT,YOUR ORDER WILL ARRIVE AT YOU SOON👌")
             break
            else: 
                print("You typed wrong.......please enter again your answer in yes or no!!")    
       
        elif take_one=='4' :
            print('Thank you for visiting!😊')
            break   
        else :print("choose correct number!")    

order_system()      
                