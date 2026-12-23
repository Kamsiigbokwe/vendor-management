from vendor_management import add_vendor, view_vendors, save_vendors, load_vendors, delete_vendor, update_vendor, user_input

def test_add_vendor_normal():
    vendors = []
    
    add_vendor(vendors, "Pizza Palace", "Pizza", "A")
    assert len(vendors) == 1
    
def test_add_vendor_boundary():
    vendors = []
    add_vendor(vendors, "G", "Burgers", "B")
    
    assert len(vendors) == 1

def test_add_vendor_erroneous():
    vendors = []
    add_vendor(vendors, "", "Pizza", "A")
    
    assert len(vendors) == 0

def test_view_vendors_normal():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"},
               {"name": "Burger House", "foodtype": "Burgers", "pitch_location": "B"}]
    result = view_vendors(vendors)
    assert len(result) == 2
    
def test_view_vendors_boundary():
    vendors = []
    result = view_vendors(vendors)
    assert len(result) == 0
    
def test_view_vendors_erroneous():
    vendors = None
    result = view_vendors(vendors)
    assert result == False
    
def test_save_vendors(tmp_path):
    
    filename = tmp_path / "vendors.csv"
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"}]
    
    save_vendors(vendors, filename)
    
    assert filename.exists()

def test_load_vendors(tmp_path):
    filename = tmp_path / "vendors.csv"
    filename.write_text("name,foodtype,pitch_location\n"
                        "Pizza Palace,Pizza,A\n"
                        "Burger House,Burgers,B\n")
    vendors = load_vendors(filename)
    assert len(vendors) == 2
    
def test_delete_vendor_normal():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"},
               {"name": "Burger House", "foodtype": "Burgers", "pitch_location": "B"}]
    
    delete_vendor(vendors, "Pizza Palace")
    assert len(vendors) == 1
    assert vendors[0]["name"] == "Burger House"
    
def test_delete_vendor_boundary():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"}]
    
    delete_vendor(vendors, "Pizza Palace")
    assert len(vendors) == 0
    
def test_delete_vendor_erroneous():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"}]
    
    delete_vendor(vendors, "Burger House")
    assert len(vendors) == 1
    assert vendors[0]["name"] == "Pizza Palace"
    
    
def test_update_vendor_normal():
    vendors = [{"name": "Fresh Juice", "foodtype": "Drinks", "pitch_location": "D"}]
    
    update_vendor(vendors, "Fresh Juice", "Burger House", "Burgers", "B")
    assert vendors[0]["name"] == "Burger House"
    
def test_update_vendor_boundary():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"}]
    
    update_vendor(vendors, "Pizza Palace", "A", "Burger House", "B")
    assert vendors[0]["name"] == "A"

def test_update_vendor_erroneous():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"}]
    
    result = update_vendor(vendors, "Pizza Palace", "", "Burgers", "B")
    
    assert result == False
    assert vendors[0]["name"] == "Pizza Palace"
    
def test_exit_program():
    assert user_input("5",[], True) == False

   
