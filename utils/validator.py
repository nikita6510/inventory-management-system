class Validator:
    def validate_non_empty_string(value):
        if not isinstance(value,str):
            raise ValueError('value must be string')
        
        elif not value.strip():
            raise ValueError('value cannot be empty')
            
            
    def validate_positive_number(value):
        if not isinstance(value,(int,float)):
            raise ValueError('value must be number')
        elif value <= 0 :
            raise ValueError('Value must be positive')
        
    
    def validate_name(name):
        Validator.validate_non_empty_string(name)
        if len(name) < 2:
            raise ValueError('name length is minimum 2 character')


    def validate_brand(brand):
        Validator.validate_non_empty_string(brand)

    def validate_category(category):
        Validator.validate_non_empty_string(category)
        
    def validate_supplier(supplier):
        Validator.validate_non_empty_string(supplier)

    def validate_price(price):
        Validator.validate_positive_number(price)

    def validate_stock(stock):
        Validator.validate_minimum_stock(stock)
    
    def validate_minimum_stock(minimum_stock):
        if not isinstance(minimum_stock,int):
            raise ValueError('stock must be an integer')
        elif minimum_stock < 0 :
            raise ValueError('Stock must 0 or greater')
   
    def validate_quantity(quantity):
        if not isinstance(quantity,int):
            raise ValueError('quantity must be an integer')
        elif quantity <= 0 :
            raise ValueError('Value must be positive')

    def validate_product_id(product_id):
        if not isinstance(product_id,str):
            raise ValueError('product_id must be start with string')
        elif not product_id.startswith("P"):
            raise ValueError("product_id must start with P")
        elif not product_id[1:].isdigit():
                raise ValueError('product_id must be ends with digits')
    

    def validate_transaction_id(transaction_id):
        if not isinstance(transaction_id,str):
            raise ValueError('Transaction_id must be start with string')
        elif not transaction_id.startswith("T"):
            raise ValueError("Transaction_id must start with T")
        elif not transaction_id[1:].isdigit():
                raise ValueError('Transaction_id must be ends with digits')
    
            

    def validate_transaction_type(transaction_type):
        Validator.validate_non_empty_string(transaction_type)
        if not transaction_type in ["sale" ,'purchase']:
            raise ValueError('Transaction have only two types') 

    

    