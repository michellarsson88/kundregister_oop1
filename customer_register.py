import csv
from customer import PrivateCustomer, CompanyCustomer

class DuplicateCustomerError(Exception):                                         
    """Kastas när någon försöker lägga till en kund med samma kund-id."""
    def __init__(self, customer_id):                                             
        self.customer_id = customer_id                                           
        super().__init__(f"Kund-id {customer_id} finns redan i registret.")      

class CustomerRegister:
    def __init__(self):                                                          
        self._customers = []                                                     

    def add(self, customer):
        for existing_customer in self._customers:
            if existing_customer.customer_id == customer.customer_id:
                raise DuplicateCustomerError(customer.customer_id)               
        self._customers.append(customer)                                         

    def remove(self, customer_id):
        for customer in self._customers:
            if customer.customer_id == customer_id:
                self._customers.remove(customer)
                return                                                           
    
    def find_by_name(self, name):
        matches = []                                                             
        for customer in self._customers:
            if name in customer.name:
                matches.append(customer)                                                         
        return matches
    
    def list_all(self):
        return list(self._customers)
    
    def save_csv(self, filename):                                               
        with open(filename, "w", encoding="utf-8", newline="") as file:         
            writer = csv.writer(file)
            writer.writerow([
                "customer_type", 
                "customer_id", 
                "name", 
                "email", 
                "city", 
                "personal_id", 
                "org_number"
                ])
            
            for customer in self._customers:
                if isinstance(customer, PrivateCustomer):
                    writer.writerow([
                        "privat",
                        customer.customer_id,
                        customer.name,
                        customer.email,
                        customer.city,
                        customer.personal_id,
                        "",
                        ])
                elif isinstance(customer, CompanyCustomer):
                    writer.writerow([
                        "företag",
                        customer.customer_id,
                        customer.name,
                        customer.email,
                        customer.city,
                        "",
                        customer.org_number,
                        ])
                    
    def load_csv(self, filename):                                               
        with open(filename, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            for row_number, row in enumerate(reader, start=2):                                                 
                try:
                    if row["customer_type"] == "privat":
                        customer = PrivateCustomer(
                            row["customer_id"],
                            row["name"],
                            row["email"],
                            row["city"],
                            row["personal_id"],
                        )
                        self.add(customer)
                    elif row["customer_type"] == "företag":
                        customer = CompanyCustomer(
                            row["customer_id"],
                            row["name"],
                            row["email"],
                            row["city"],
                            row["org_number"],
                        )
                        self.add(customer)
                    else:
                        raise ValueError(f"Okänd kundtyp: {row['customer_type']}")
                except (ValueError, DuplicateCustomerError) as error:
                    print(f"Hoppa över rad {row_number}: {error}")











