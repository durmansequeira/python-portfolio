from pathlib import Path
import csv
import ipaddress

PROJECT_DIR = Path(__file__).resolve().parent

DEFAULT_INVENTORY = (
    PROJECT_DIR / "data" / "devices.csv"
    )

def load_inventory(inventory_path):
    devices = []
    
    with inventory_path.open(
        "r",
        newline="",
        encoding="utf-8",
    )as file:
        
        reader = csv.DictReader(file)
        for row in reader:
            devices.append(row)
        
        return devices
    
def validate_inventory(devices):
    errors = []
    for device in devices:
        name = device["name"].strip()
        device_type = device["device_type"].strip()
        host = device["host"].strip()
        
        #checking if everything is empty first:
        all_empty = name == "" and device_type == "" and host == ""
        
        if all_empty:
            errors.append("Device has empty fields.")
        else:
           if name == "":
            errors.append("Device has no name.")
           if device_type == "":
            errors.append("Device has no type.")
           if host == "":
            errors.append("Device has no host.")

    return errors


        
def main():
    inventory = load_inventory(DEFAULT_INVENTORY)
    
    errors = validate_inventory(inventory)
    
    if len(errors) > 0:
        print("Inventory validation failed:")
        
        for error in errors:
        
          print(f"  - {error}")
        return 1
    print("Inventory: ")
    
    for device in inventory:
        print(f" -{device['name']}, {device['device_type']}, {device['host']}")
        
if __name__ == "__main__":
    main()
        