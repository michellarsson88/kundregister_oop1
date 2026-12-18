class Customer:
    def __init__(self, customer_id, name, email, city):
        name = name.strip().title()                                
        if name == "":                                       
            raise ValueError("Namn saknas")

        self.customer_id = customer_id
        self.name = name                 
        self.email = email
        self.city = city.strip().title()

    @property
    def email(self):
        return self._email

    @email.setter                                                               
    def email(self, value):                                                     
        if not isinstance(value, str) or value.count("@") != 1:                 
            raise ValueError("E-postadressen måste vara text och innehålla exakt ett @.")
        if value.startswith("@"):
            raise ValueError("E-postadressen måste ha text före @")
        if value.endswith("@"):
            raise ValueError("E-postadressen måste ha text efter @")
        self._email = value.lower()                                             

    def label(self):
        return "Kund"
        
    def __str__(self):
        return f"{self.customer_id} - {self.name}"

class PrivateCustomer(Customer):
    def __init__(self, customer_id, name, email, city, personal_id):
        super().__init__(customer_id, name, email, city)
        self.personal_id = personal_id

    def label(self):
        return "Privatkund"

class CompanyCustomer(Customer):
    def __init__(self, customer_id, name, email, city, org_number):
        super().__init__(customer_id, name, email, city)
        self.org_number = org_number

    def label(self):
        return "Företagskund"





