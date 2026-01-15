import sys
if len(sys.argv)==4:
    script_name=sys.argv[0]
    name=sys.argv[1]
    age=sys.argv[2]
    address=sys.argv[3]
else:
    script_name=sys.argv[0]
    name="Abhijith"
    age=20
    address="Arvind nagar"

print(f"Name is:{name}")    
print(f"Age is:{age}")    
print(f"Address is:{address}")    
