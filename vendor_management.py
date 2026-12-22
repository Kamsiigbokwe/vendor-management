import csv

def add_vendor(vendors, name, foodtype, pitch_location):
    name = input("Enter vendor name: ")
    foodtype = input("Enter the food type: ")
    pitch_location = input("Enter the pitch location: ")
    
    if name == "" or foodtype == "" or pitch_location == "" :
        print("No vendor found")
        return False
        
        
    vendor_details = {
        "name": name,
        "foodtype": foodtype,
        "pitch_location": pitch_location
    }
    vendors.append(vendor_details)
    save_vendors(vendors)
    

def view_vendors(vendors):
    try:
        with open("vendors.csv","r") as file:
           reader = csv.DictReader(file)
           for row in reader:
            print(row)
    except FileNotFoundError:
        print("File not found")
    

def save_vendors(vendors, filename):

    with open(filename,"w") as file:
        file.write("name,foodtype,pitch_location\n")
        
        for vendor in vendors:
            line=(f'{vendor["name"]},'
                  f'{vendor["foodtype"]},'
                  f'{vendor["pitch_location"]}\n')
            file.write(line)
            
def load_vendors(filename):
    vendors=[]
    with open("vendors.csv", "r")as file:
        reader = csv.DictReader(file)
        for row in reader:
            vendors.append(row)
        return vendors

def delete_vendor(vendors, name):   
    name = input("Enter vendor name to delete: ")
    for vendor in vendors:
        if vendor["name"] == name:
            vendors.remove(vendor)

def update_vendor(vendors, old_name, new_name, new_foodtype, new_pitch_location):
    if new_name == "" or new_foodtype == "" or new_pitch_location == "":
       print("Fill in all fields")
       return False
   
    for vendor in vendors:
        if vendor["name"] == old_name:
           vendor["name"] = new_name
           vendor["foodtype"] = new_foodtype
           vendor["pitch_location"] = new_pitch_location
           return True
       
    return False
        

def user_input(choice, vendors, running):
    if choice == "5":
        exit_program()
        return False

def exit_program():
    print("Done!")

