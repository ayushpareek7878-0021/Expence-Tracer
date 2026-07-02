class Expences:
    def __init__(self,amount,categories,date):
        
        self.amount = amount
        self.categories = categories
        self.date = date

    def display(self):
        print("amount",self.amount)
        print("categories",self.categories)  
        print("date",self.date)


    def set_amount(self, new_amount):
        self.amount = new_amount
    def set_categories(self, new_categories):
        self.categories = new_categories
    def set_date(self, new_date):
        self.date = new_date        
# e1 = Expences(1000,"fast food","11-2-2026")
# e1.display()         

class Expence_tracermanage:
        def __init__(self):
             self.Expence = []
             self.load_expence()

        def load_expence(self):
            try:
                with open("expence.txt", "r") as file:
                    for line in file:
                        data = line.strip().split(",")
                        exp = Expences( # yha pr ya jo name h expence ya class name h 
                            int(data[0]),
                            data[1].strip(),
                            data[2].strip()
                            )
                        
                        self.Expence.append(exp)

            except FileNotFoundError:
                pass
                         
        
           

        def save_expence(self, exp):
            with open("expence.txt", "a") as file:
                file.write(
                    f" {exp.amount},{exp.categories},{exp.date}\n"
                )     
        

        def rewrite_file(self): # ya es liya lik rhe h take update k baad be change hota rhe agr ya nhi lika ga to update k baad m file kuch change nhi hoga ap ya use kiya h to update ma jo change kiya h vo hojaye ga
            with open("expence.txt", "w") as file:
                for exp in self.Expence:
                    file.write(
                        f"{exp.amount},{exp.categories},{exp.date}\n"
                        )


        def add_expence(self):
            while True: 
                print("welcome in expence tracer enter expenses")
                en_amount = int(input("enter amount: "))
                en_categories = input("enter categories where is spend: ")
                en_date = input("enter a date: ")
                expence_object = Expences(en_amount,en_categories,en_date)
                self.Expence.append(expence_object)
                self.save_expence(expence_object)
                print("expences add succeefully")
                # total_expence = en_amount
                # print(total_expence)
                choice = input("enter add more expences(yes/no): ")
                if choice.lower() == "no":
                     
                     break
                
        def view_expence(self):
            # choice = input("want to view expence(yes/no): ")
            # if choice == "no":
            #     return
            
            if len(self.Expence) == 0:
                print("not expence present")
                return
    
            for i in self.Expence:
                i.display()       
                
        
        def update_expence(self):
            while True:
                ent_categories = input("enter a categories for update: ")
                found = False
                for i in self.Expence:
                    if i.categories.lower() == ent_categories.lower():
                        print("categories found start update")

                        new_amount = input("enter a new amount: ")
                        if new_amount != "":
                            i.set_amount(int(new_amount))


                        new_categories = input("enter a new categories: ")
                        if new_categories != "":
                            i.set_categories(new_categories)

                        new_date = input("enter a new date: ")
                        if new_date != "":
                            i.set_date(new_date)   
                        found = True
                        self.rewrite_file()
                        print("expence update successful")
                        choice = input("enter for more updater(yes/no): ")
                        if choice == "no":
                            return 

                           
                if found == False:
                    print("item not present")           


        def search_expence(self):
             while True:
                # want_search = input("enter you want to search(yes/no): ")
                # if want_search == "no":
                #     return  
                se_categories = input("enter a name of catgories who search: ")
                found = False
                for i in self.Expence:
                  if i.categories.lower() == se_categories.lower():
                       i.display()
                    #    print("expence is present")
                       found = True
                       
                if found == False:
                  
                 print("expence not present")  
                 
                choice = input("enter for more search(yes/no)")
                if choice == "no":
                    break 

        def delete_expence(self):
            while True:
                # want_delete = input("you want delete(yes/no): ")
                # if want_delete == "no":
                #     return

                de_categories = input("enter name of categories for delete: ")
                found = False
                for i in self.Expence:
                    if i.categories.lower() == de_categories.lower():
                        self.Expence.remove(i)
                        self.rewrite_file()
                        print("expence delete succesfully")
                        found = True
                        break

                if found == False:
                    print("expence not present") 

                choice = input("enter for more delete(yes/no): ")
                if choice == "no":
                    break 

        def total_expence(self): # ya apna aap he int number ko he add kr ga 
            total = 0
            for i in self.Expence:
                total += i.amount 
            print("total expences: ",total)    


# object bnaya h
tracker = Expence_tracermanage()
while True:
     
                
     print("choice expence tracer")
     print("1. add_expence")
     print("2. view_expence")
     print("3. update_expence")
     print("4. search_expence")
     print("5. delete_expence")
     print("6. total_expence")

     choice = input("enter your choice: ")
     if choice == "1":
      tracker.add_expence() 
     elif choice == "2":
        tracker.view_expence()
     elif choice == "3":
        tracker.update_expence()  
     elif choice == "4":
        tracker.search_expence()        
     elif choice == "5":
        tracker.delete_expence() 
     elif choice == "6":
         tracker.total_expence()   
     else:
         print("invalid choice")   




# manager = Expence_tracermanage()
# manager.add_expence() 
# manager.view_expence() 
# manager.search_expence()
# manager.delete_expence()    




