import csv

def add_vendor(vendors):
  while True:
    name = input("Enter vendor name: ").strip().lower()
    if name == "":
       continue
    break
  
  while True:
    foodtype = input("Enter the food type: ").strip().lower()
    if foodtype == "":
        continue
    break
    
  while True:
    pitch_location = input("Enter the pitch location: ").strip().upper()
    if pitch_location == "":
        continue
    break
 
  vendor_details = {
        "name": name,
        "foodtype": foodtype,
        "pitch_location": pitch_location
    }
  vendors.append(vendor_details)
  save_vendors(vendors)
  print()
  print("Vendor Added!")
    

def view_vendors(vendors):
    try:
        with open("vendors.csv","r") as file:
           reader = csv.DictReader(file)
           print()
           print("----Available vendors----")
           print()
           for row in reader:
            print(row)
    except FileNotFoundError:
        print("File not found")
    

def save_vendors(vendors, filename="vendors.csv"):

    with open(filename,"w") as file:
        file.write("name,foodtype,pitch_location\n")
        
        for vendor in vendors:
            line=(f'{vendor["name"]},'
                  f'{vendor["foodtype"]},'
                  f'{vendor["pitch_location"]}\n')
            file.write(line)
            
def load_vendors(filename="vendors.csv"):
    vendors=[]
    with open("vendors.csv", "r")as file:
        reader = csv.DictReader(file)
        for row in reader:
            vendors.append(row)
        return vendors

def delete_vendor(vendors):   
    while True:
      name = input("Enter vendor name to delete: ").strip().lower()
      
      if name == "":
          print()
          print("Please enter vendor name to delete")
          continue
      
      for vendor in vendors:
        if vendor["name"] == name:
            vendors.remove(vendor)
            save_vendors(vendors)
            print()
            print("Vendor has been deleted")
            break
      
      else: 
        print()
        print("Vendor not found")
        continue
      break
        
def update_vendor(vendors):
    while True:
       old_name = input("Enter vendor name: ").strip().lower()
       if old_name == "":
              print()
              print("Please enter vendor name to update")
              continue
       break
          
    for vendor in vendors:
        if vendor["name"] == old_name:
            break
    else:
        print("Vendor not found")
        return
        
    new_name = input("Enter new vendor name: ").strip().lower()
    new_foodtype = input("Enter new foodtype: ").strip().lower()
    new_pitch_location = input("Enter new pitch location: ").strip().upper()
    
    vendor["name"] = new_name
    vendor["foodtype"] = new_foodtype
    vendor["pitch_location"] = new_pitch_location
    save_vendors(vendors)
    print("Vendor updated")
    

def user_input(choice, vendors, running):
    if choice == "5":
        exit_program()
        return False
    elif choice == "1":
        add_vendor(vendors)
    elif choice == "2":
        view_vendors(vendors)
    elif choice == "3":
        update_vendor(vendors)
    elif choice == "4":
        delete_vendor(vendors)
    return running 

def exit_program():
    print("Done!")
    
def main():
    vendors = load_vendors()
    running = True
    while running:
        print("--------------------------")
        print("Vendor Management System")
        print("--------------------------")
        print()
        print("1. Add Vendor")
        print("2. View Vendors")
        print("3. Update Vendor")
        print("4. Delete Vendor")
        print("5. Exit")
        
        choice = input("Select an option from (1 - 5): ")
        
        running = user_input(choice, vendors, running)
    
if __name__ == "__main__":
        main()
 