from models.product import Product
from models.transaction import Transaction
from utils.validator import Validator
import json
import csv
class InventorySystem:
    def __init__(self):
        self.products = []
        self.transactions =[]
        self.categories = [
            "Electronics",
            "Grocery",
            "Clothing",
            "Stationery"
        ]
        
        self.next_product_id=1001
        self.next_transaction_id=1

        self.load_data()

    def add_product(self,product):
        for p in self.products:
            if p.product_id == product.product_id:
                raise ValueError("Product already exists")
            
        self.products.append(product)
        self.save_data()
        
    def view_products(self):
        if not self.products:
            print("No products available")
            return
        print("\n==========PRODUCT LIST==========\n")
        for product in self.products:
            print(product)
            print('-' * 40)
            

    def search_product(self,product_id):
        for p in self.products:
            if p.product_id == product_id:
                return p
            
        return None
        

    def delete_product(self,product_id):
        product = self.search_product(product_id)
        if product:
               
            self.products.remove(product)
            self.save_data()
            return "product delete Successfully"
        else:
            return "Product not found"

    def sell_product(self,product_id,quantity):
        Validator.validate_quantity(quantity)
        product = self.search_product(product_id)
        if product:
            if  product.stock >= quantity:
                product.stock -= quantity
                transaction = Transaction(
                    f"T{self.next_transaction_id}",
                        product.product_id,
                        product.name,
                        "sale",
                        quantity,
                        product.price
                     )

                self.transactions.append(transaction)

                self.next_transaction_id += 1

                self.save_data()
                return "Product sold successfully!!"
            else:
                return "Not enough stock"
        else:
           return "Product Not Found"     

        

    def purchase_stock(self,product_id,quantity):
        Validator.validate_quantity(quantity)
        product = self.search_product(product_id)
        if product:
            product.stock += quantity
            transaction = Transaction(
                f"T{self.next_transaction_id}",
                        product.product_id,
                        product.name,
                        "purchase",
                        quantity,
                        product.price
                    )

            self.transactions.append(transaction)

            self.next_transaction_id += 1

            self.save_data()
            return "Stock Purchased Successfully!!"
        else:
            return "Product Not Found"

    def low_stock_alert(self):
        low_stock_items=[]
        for p in self.products:
            if p.check_low_stock():
                low_stock_items.append(p)
        if low_stock_items:
                   
            return low_stock_items 
        else:

            return "No Low stocks products"
            

    def product_statistics(self):
        
        return (
            f"Total Products : {len(self.products)}\n"
            f"Total Categories : {len(set(p.category for p in self.products))}\n"
            f"Total Stock Unit : {sum(p.stock for p in self.products)}\n"
            f"Low Stock Count : {sum(1 for p in self.products if p.check_low_stock())}\n"
            f"Out of Stock Count : {sum(1 for p in self.products if p.stock == 0)}\n"

        )



    def revenue_report(self):
         return (
             f"Total Sale Transaction : {sum(1 for t in self.transactions if t.transaction_type == 'sale')}\n"
             f"Total products Sold :  {sum(t.quantity for t in self.transactions if t.transaction_type == 'sale')}\n"
             f"Total Revenue Generate : {sum(t.total_amount for t in self.transactions if t.transaction_type == 'sale')}"

         )


    def transaction_history(self,transaction_type):
        if transaction_type == None:
                 return self.transactions
        filtered_transactions = []
        for t in self.transactions:   
            if t.transaction_type == transaction_type:
                filtered_transactions.append(t)
            
        return filtered_transactions
       

    def sort_products(self,by,reverse):
            if by == "name":
                if reverse:
                    self.products.sort(key= lambda p:p.name,reverse=reverse)
                else:
                    self.products.sort(key = lambda p:p.name,reverse =False)
            if by == "price":
                if reverse:
                    self.products.sort(key= lambda p:p.price,reverse=reverse)
                else:
                    self.products.sort(key = lambda p:p.price,reverse =False)
            if by == "stock":
                if reverse:
                    self.products.sort(key= lambda p:p.stock,reverse=reverse)
                else:
                    self.products.sort(key = lambda p:p.stock,reverse =False)
            return self.products
    def export_products_csv(self):
        with open("exports/products.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Product Id", "Name", "Brand", "Category", "Price", "Stock","Supplier"])

            for p in self.products:
                writer.writerow([
                    p.product_id,
                    p.name,
                    p.brand,
                    p.category,
                    p.price,
                    p.stock,
                    p.supplier
                ])

        print("Products exported successfully!")

    def export_transactions_csv(self):
        with open('exports/transaction.csv','w',newline='',encoding='utf-8')as file:
            writer = csv.writer(file)

            writer.writerow(['Transaction Id','Product Id','Type','Quantity','Amount','Timestamp'])

            for t in self.transactions:
                writer.writerow([
                    t.transaction_id,
                    t.product_id,
                    t.transaction_type,
                    t.quantity,
                    t.total_amount,
                    t.timestamp
                ])
        print('Transactions exported successfully!')


    def save_data(self):
        products_data=[]

        for p in self.products:
            products_data.append(p.to_dict())

        with open('data/products.json','w',encoding='utf-8')as f:
            json.dump(products_data,f,indent=4)


        transactions_data=[]
        for t in self.transactions:
            transactions_data.append(t.to_dict())

        with open('data/transactions.json','w',encoding='utf-8')as f:
            json.dump(transactions_data,f,indent=4)

        categories_data = self.categories
        with open('data/categories.json','w',encoding='utf-8')as f:
            json.dump(categories_data,f,indent=4)

    def load_data(self):
        try:
            with open('data/products.json','r',encoding='utf-8')as f:
                products_data = json.load(f)
                self.products=[]
                for p_data in products_data:
                    product = Product.from_dict(p_data)
                    self.products.append(product)

            with open('data/transactions.json','r',encoding='utf-8')as f:
                transactions_data = json.load(f)
                self.transactions=[]
                for t_data in transactions_data:
                    transaction = Transaction.from_dict(t_data)
                    self.transactions.append(transaction)

            with open('data/categories.json','r',encoding='utf-8')as f:
                categories_data = json.load(f)
                self.categories = categories_data

            if self.products:
                last_id = max(
                    int(p.product_id[1:]) 
                    for p in self.products
                    )
                self.next_product_id = last_id + 1


            if self.transactions:
                last_id=max(
                    int(t.transaction_id[1:]) 
                    for t in self.transactions
                )
                self.next_transaction_id = last_id + 1
        except FileNotFoundError:
            pass
                    
                   
