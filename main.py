from customer import PrivateCustomer
from customer_register import CustomerRegister, DuplicateCustomerError

register = CustomerRegister()

try:
    register.load_csv("kunder.csv")
except OSError as error:
    print(f"Kunde inte läsa kundfilen. {error}")
    raise SystemExit(1)

print(f"Antal inlästa kunder: {len(register.list_all())}")
for customer in register.list_all():
    print(customer)

search_name = input("Sök på kundnamn: ")
for customer in register.find_by_name(search_name):
    print(customer)

customer_id = input("Den nya kundens kund-id: ")
name = input("Den nya kundens namn: ")
email = input("Den nya kundens e-post: ")
city = input("Den nya kundens stad: ")
personal_id = input("Den nya kundens personnummer: ")

try:
    new_customer = PrivateCustomer(customer_id, name, email, city, personal_id)
    register.add(new_customer)
    print(new_customer)
except (ValueError, DuplicateCustomerError) as error:
    print(f"Kunde inte lägga till kunden. {error}")

remove_id = input("Ange kund-id för kunden du vill ta bort (Enter för att hoppa över): ")
if remove_id:
    register.remove(remove_id)

try:
    register.save_csv("kunder_export.csv")
except OSError as error:
    print(f"Kunde inte spara kundfilen. {error}")