import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from system.inventory_system import InventorySystem
from models.product import Product
inventory=InventorySystem()
print('System Started')

while True:

    print("\n" + "="*50)
    print("\n=========== INVENTORY MANAGEMENT SYSTEM ==========")
    print("\n" + "="*50)
    print('1. Add Product')
    print('2. View Products')
    print('3. Search Product')
    print('4. Update Product')
    print('5. Delete Product')
    print('6. Sell Product')
    print('7. Purchase Stock')
    print('8. Low Stock Alert')
    print('9. Product Statistics')
    print('10. Revenue Report')
    print('11. Transaction History')
    print('12. Sort Products')
    print('13. Export Product CSV')
    print('14. Export Transaction CSV')
    print('15. Exit')

    try:

        choice=int(input('\nEnter Choice:'))


        if choice == 1:
            
            name=input('Enter Product Name : ')
            brand = input('Enter Product Brand : ')

            print('\nCategories :')
            for i,cat in enumerate(inventory.categories,start=1):
                print(f"{i}. {cat}")
            print(f"{len(inventory.categories) + 1}. Other")

            category_choice = int(input("Choose Category : "))
            if category_choice < 1 or category_choice > len(inventory.categories) + 1:
                print("Invalid Category Choice") 
                continue

            if category_choice == len(inventory.categories) +1:
                category = input("Enter New Category : ")
                inventory.categories.append(category)
                inventory.save_data()
            else:
                category= inventory.categories[category_choice - 1]

            
            price=float(input('Enter Product Price :'))
            stock=int(input('Enter Stock : '))
            minimum_stock = int(input('Enter Minimum Stock : '))
            supplier=input('Enter Supplier : ')

            product_id =f"P{inventory.next_product_id}"

            product = Product(
                product_id,
                name,
                brand,
                category,
                price,
                stock,
                minimum_stock,
                supplier
            )
            inventory.add_product(product)
            inventory.next_product_id +=1

            print('Product Added Successfully!!!')
        elif choice == 2:
            inventory.view_products()


        elif choice == 3:

            product_id =input('Enter Product Id to Search : ')
            product = inventory.search_product(product_id)
            if product :
                print('\nProduct Found: \n')

                print(product)
            else :
                print('Product Not Found!')


        elif choice == 4:

            product_id =input('Enter Product Id to Update : ')
            product = inventory.search_product(product_id)
            if product:
                print('What do you want to update ?')
                print('1. Stock')
                print('2. Price')
                print('3. Supplier')

                update_choice = int(input('Enter choice:'))
                if update_choice == 1:
                    new_stock = int(input('Enter new Stock : '))
                    product.update_stock(new_stock)
                    inventory.save_data()
                    print('Stock Updated Successfully!!!')

                elif update_choice == 2:
                    new_price = float(input('Enter new Price : '))
                    product.update_price(new_price)
                    inventory.save_data()
                    print('Price Updated Successfully!!!')
                elif update_choice == 3:
                    new_supplier = input('Enter new Supplier : ')
                    product.update_supplier(new_supplier)
                    inventory.save_data()
                    print('Supplier Updated Successfully!!!')
                else:
                    print('Invalid update option!') 
            else:
                print('Product Not Found!')


        elif choice == 5:

            product_id =input('Enter Product Id to Delete : ')
            product = inventory.search_product(product_id)
            if product:
                print(product)
                confirm = input('\nAre you sure you want to delete this product ? (y/n) : ')
                if confirm.lower() == 'y':
                        result = inventory.delete_product(product_id)
                        print(result)
                else:
                    print('Deletion Cancelled!')
            else:
                print('Product Not Found!')
            
             
           
        elif choice == 6:

            product_id = input('Enter Product Id to Sell : ')
            product = inventory.search_product(product_id)
            if product:
                print(product)
                quantity = int(input('Enter Quantity to Sell : '))
                result = inventory.sell_product(product_id,quantity)
                print(result)
            else:
                print('Product Not Found!')
        elif choice == 7:
            product_id = input('Enter Product Id to Purchase : ')
            product = inventory.search_product(product_id)
            if product:
                print(product)
                quantity = int(input('Enter Quantity to Purchase : '))
                result = inventory.purchase_stock(product_id,quantity)
                print(result)
            else:
                print('Product Not Found!')
        elif choice == 8:
            low_stock =inventory.low_stock_alert()
            if isinstance(low_stock,list):
                print('\n========= LOW STOCK PRODUCTS =========\n')
                for product in low_stock:
                    print(product)
                    print('-' * 40)
            
            else:
                print(low_stock)
            
        elif choice == 9:
            
            print('\n===== PRODUCT STATISTICS =====\n')
            print(inventory.product_statistics())
        elif choice == 10:
            print('\n===== REVENUE REPORT =====\n')
            print(inventory.revenue_report())
        elif choice == 11:
            print('\n1. All Transactions')
            print('2. Sales Transactions')
            print('3. Purchase Transactions')

            transaction_choice = int(input('Enter choice:'))
            if transaction_choice == 1:
                transactions = inventory.transaction_history(None)
            elif transaction_choice == 2:
                transactions = inventory.transaction_history('sale')
            elif transaction_choice == 3:
                transactions = inventory.transaction_history('purchase')
            else:
                print('Invalid choice!')
                continue
            if transactions:
                print('\n===== TRANSACTION HISTORY =====\n')
                for transaction in transactions:
                    print(transaction)
                    print('-' * 40)
            else:
                print('No transactions found!')
        elif choice == 12:
            print('\nSort Products By')
            print('1. Name')
            print('2. Price')
            print('3. Stock')

            sort_choice = int(input('Enter choice:'))
            if sort_choice == 1:
                by = 'name'
            elif sort_choice == 2:
                by = 'price'
            elif sort_choice == 3:
                by = 'stock'
            else:
                print('Invalid choice!')
                continue
            order = input('Descending order ? (y/n) : ')
            reverse = order =='y'
            products = inventory.sort_products(by,reverse)
            print('\n========== SORTED PRODUCTS ==========\n')
            for product in products:
                print(product)
                print('-' * 40)
        elif choice == 13:
            inventory.export_products_csv()
        elif choice == 14:
            inventory.export_transactions_csv()
        elif choice == 15:
            print('Thank you for using the Inventory Management System. Goodbye!')
            break

    except ValueError as e:
        print(f"Error : {e}")

    except Exception as e:
        print(f"Unexpected Error: {e}") 
