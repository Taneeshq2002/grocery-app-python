import random
import re
class Customer:
    users=[]
    unique_mails=set()
    def __init__(self,name,email,password,address,contact):
        validated_name=self.validateName(name)
        validated_email=self.validateEmail(email)
        validated_password=self.validatePassword(password)
        validated_address=self.validateAddress(address)
        validated_contact=self.validateContact(contact)
     
        user_id=self.generateId()

        self.user_id=user_id
        self.name=validated_name
        self.email=validated_email
        self.password=validated_password
        self.address=validated_address
        self.contact=validated_contact
        Customer.users.append(self)
        Customer.unique_mails.add(self.email)
        print(len(Customer.users))
    
    #getters
    def getName(self):
        return self.name
    def getEmail(self):
        return self.email
    def getPassword(self):
        return self.password
    def getAddress(self):
        return self.address
    def getContact(self):
        return self.contact

    def validateName(self,name):
        if len(name)>50:
            raise ValueError("Name should have less than 50 characters")
        return name
    def validatePassword(self,password):
        if  not (len(password)>6 and len(password)<=12):
            raise ValueError("Password should have length between 6 and 12 characters")
        return password
    def validateAddress(self,address):
        if len(address)>100:
            raise ValueError("Length of address shoould be less than 100 characters")
        return address
    def validateContact(self,contact):
        if not len(contact)==10:
            raise ValueError("Contact should be 10 digits long")
        return contact
    def validateEmail(self,email):
        if not re.match(r"[^@]+@+[^@]+\.[^@]",email):
            raise ValueError("Invalid email format")
        if email in Customer.unique_mails:
            raise ValueError("Email already exists")
        return email
    def generateId(self):
        new_id= str(random.randint(10000,99999))
        for user in Customer.users:
            if new_id==user.user_id:
                return
        
        return new_id
                
    def getAllUsers(self):
        for user in Customer.users:
            print(f"{user.user_id}:{user.name}")
    def clearAll(self):
        del Customer.users