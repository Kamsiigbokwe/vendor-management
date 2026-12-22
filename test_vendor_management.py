def test_add_vendor():
    vendors = []
    
    add_vendor(vendors, "Pizza Palace", "Pizza", "A")
    assert len(vendors) == 1

def test_view_vendors():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"},
               {"name": "Burger House", "foodtype": "Burgers", "pitch_location": "B"}]
    result = view_vendors(vendors)
    assert len(result) == 2
    
def test_save_vendors(tmp_path):
    
    filename = tmp_path / "vendors.csv"
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"},
               {"name": "Burger House", "foodtype": "Burgers", "pitch_location": "B"}]
    
    save_vendors(vendors, filename)
    
    assert filename.exists()

def test_load_vendors(tmp_path):
    filename = tmp_path / "vendors.csv"
    filename.write_text("name,foodtype,pitch_location\n"
                        "Pizza Palace,Pizza,A\n"
                        "Burger House,Burgers,B\n")
    vendors = load_vendors(filename)
    assert len(vendors) == 2
    
def test_delete_vendor():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"},
               {"name": "Burger House", "foodtype": "Burgers", "pitch_location": "B"}]
    
    delete_vendor(vendors, "Pizza Palace")
    assert len(vendors) == 1
    assert vendors[0]["name"] == "Burger House"
    
def test_update_vendor():
    vendors = [{"name": "Pizza Palace", "foodtype": "Pizza", "pitch_location": "A"}]
    
    update_vendor(vendors, "Pizza Palace", "Burger House", "Burgers", "B")
    assert vendors[0]["name"] == "Burger House"

def test_exit_program():
    assert user_input("5",[], True) == False