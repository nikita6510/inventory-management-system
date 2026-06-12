from utils.validator import Validator
from datetime import datetime

class Product:
    def __init__(self,product_id,name,brand,category,price,stock,minimum_stock,supplier):
        Validator.validate_product_id(product_id)
        self.product_id=product_id
        Validator.validate_name(name)
        self.name=name
        Validator.validate_brand(brand)
        self.brand=brand
        Validator.validate_category(category)
        self.category=category
        Validator.validate_price(price)
        self.price=price
        Validator.validate_stock(stock)
        self.stock=stock
        Validator.validate_minimum_stock(minimum_stock)
        self.minimum_stock =minimum_stock
        Validator.validate_supplier(supplier)
        self.supplier = supplier
        self.date_added =datetime.now()


    def __str__(self):
        return (
                f"Product Id    : {self.product_id}\n"
                f"Name          : {self.name}\n" 
                f"Brand         : {self.brand}\n" 
                f"Category      : {self.category}\n" 
                f"Price         : {self.price}\n" 
                f"Stock         : {self.stock}\n"
                f"Minimum Stock : {self.minimum_stock}\n"
                f"Supplier      : {self.supplier}\n" 
                f"Status        : {self.get_stock_status()}\n" 
                f"Date Added    : {self.date_added}" 
                )
        

    def update_stock(self,new_stock):
        Validator.validate_stock(new_stock)
        self.stock = new_stock

    def update_price(self,new_price):
        Validator.validate_price(new_price)
        self.price=new_price

    def update_supplier(self,new_supplier):
        Validator.validate_supplier(new_supplier)
        self.supplier = new_supplier

    def check_low_stock(self):  
        return self.stock <= self.minimum_stock

    def get_stock_status(self):
        if self.stock ==0:
            return "Out of Stock"
        elif self.stock <= self.minimum_stock:
            return "Low Stock"
        else:
            return "In Stock"


    def to_dict(self):
       return{
                'product_id':self.product_id,
                'name':self.name,
                'brand':self.brand,
                'category':self.category,
                'price':self.price,
                'stock':self.stock,
                'minimum_stock':self.minimum_stock,
                "supplier":self.supplier,
                'status':self.get_stock_status(),
                'date_added':str(self.date_added)
       }

        

    @classmethod
    def from_dict(cls,data):
        obj= cls(
            data['product_id'],
            data['name'],
            data['brand'],
            data['category'],
            data['price'],
            data['stock'],
            data['minimum_stock'],
            data['supplier'],
        )
        obj.date_added=data['date_added']

        return obj
