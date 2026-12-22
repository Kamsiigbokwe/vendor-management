import csv

def add_vendor(vendors, name, foodtype, pitch_location):
    
    
    vendor_details = {
        "name": name,
        "foodtype": foodtype,
        "pitch_location": pitch_location
    }
    vendors.append(vendor_details)
    

def view_vendors(vendors):
    return vendors

def save_vendors(vendors, filename):
    pass
    #with open(filename,"w") as file:
     #   file.write("name,foodtype,pitch_location\n")
        
       # for vendor in vendors:
         #   line=(f'{vendor["name"]},'
                #  f'{vendor["foodtype"]},'
                 # f'{vendor["pitch_location"]}\n')
            #file.write(line)
            
def load_vendors(filename):
    pass

def delete_vendor(vendors, name):
    pass

def update_vendor(vendors, name):
    pass

def user_input(choice, vendors, running):
    pass

def exit_program():
    pass

