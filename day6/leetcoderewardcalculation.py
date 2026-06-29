#inheritance

class VISACARD:
    def __init__(self,holder_name,card_number):
        self.holder_name=holder_name
        self.card_number=card_number
        
    def display_details(self):
        print(self.holder_name)
        print(self.card_number)
        
    def compute_reward(self,amount):
        reward=amount*0.01
        print("The reward for visa is :",reward)
        
class HPVISACARD(VISACARD):
    def compute_reward(self,purchase_type,amount):
        reward=amount*0.01
        if purchase_type== "fuel":
            reward+=10
        print("Reward for HPVISA : ",reward)
        
#INPUT
card_type=input("Enter  VISA/HPVISA").strip()
if card_type not in ["VISA","HPVISA"]:
    print("INVALID CARD CHOICE")
else:
    holder_name=input("enter name: ").strip()
    card_number=input("enter card number: ").strip()
    amount=float(input("Enter amount :"))
    purchase_type=input("Enter purchase type: ").strip()
    
    if card_type=="VISA":
        card=VISACARD(holder_name,card_number)
    else:
         card=HPVISACARD(holder_name,card_number)
    card.display_details()
    card.compute_reward(purchase_type,amount)
        