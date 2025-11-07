## Utility to write credential to a .env file


username = input("Enter your Odoo username (email): ")
apikey = input("Enter your Odoo API Key (password): ")

with open(".env", "w") as f:
    f.write(f"ODOO_USERNAME={username}\n")
    f.write(f"ODOO_API_KEY={apikey}\n")
