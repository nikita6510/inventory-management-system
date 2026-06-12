from utils.validator import Validator
from datetime import datetime
class Transaction:
    def __init__(self,transaction_id,product_id,product_name,transaction_type,quantity,unit_price):
        Validator.validate_transaction_id(transaction_id)
        self.transaction_id = transaction_id
        Validator.validate_product_id(product_id)
        self.product_id = product_id
        Validator.validate_name(product_name)
        self.product_name=product_name
        Validator.validate_transaction_type(transaction_type)
        self.transaction_type = transaction_type
        Validator.validate_quantity(quantity)
        self.quantity = quantity
        Validator.validate_price(unit_price)
        self.unit_price= unit_price
        self.total_amount = self.quantity * self.unit_price

        self.timestamp = datetime.now()



    def __str__(self):
        return (
            f"Transaction Id :{self.transaction_id}\n"
            f"Product Id :{self.product_id}\n"
            f"Product Name :{self.product_name}\n"
            f"Transaction Type :{self.transaction_type}\n"
            f"Quantity :{self.quantity}\n"
            f"Unit Price :{self.unit_price}\n"
            f"Total Amount :{self.total_amount}\n"
            f"Timestamp :{self.timestamp}\n"
        )

    def to_dict(self):
        return {
            'transaction_id':self.transaction_id,
            'product_id':self.product_id,
            'product_name':self.product_name,
            'transaction_type':self.transaction_type,
            'quantity':self.quantity,
            'unit_price':self.unit_price,
            'total_amount':self.total_amount,
            'timestamp':self.timestamp.isoformat(),
        }

    @classmethod
    def from_dict(cls,data):
        obj= cls(
            data['transaction_id'],
            data['product_id'],
            data['product_name'],
            data['transaction_type'],
            data['quantity'],
            data['unit_price'],
        )
        obj.timestamp =datetime.fromisoformat(data['timestamp'])
        return obj

    def is_sale(self):
        return self.transaction_type == "sale"

    def is_purchase(self):
        return self.transaction_type == "purchase"