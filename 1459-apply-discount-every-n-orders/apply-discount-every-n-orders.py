from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.customer_count = 0
        # Every nth customer gets a discount
        self.n = n
        # Discount percentage
        self.discount = discount
        # Dictionary mapping product ID to its price
        self.product_price_map = {product_id: price 
                                  for product_id, price in zip(products, prices)}

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.customer_count += 1
      
        # Check if current customer is eligible for discount (every nth customer)
        discount_percentage = self.discount if self.customer_count % self.n == 0 else 0
      
        # Calculate total bill
        total_bill = 0.0
        for product_id, quantity in zip(product, amount):
            # Calculate subtotal for this product
            subtotal = self.product_price_map[product_id] * quantity
            # Apply discount if eligible and add to total
            total_bill += subtotal - (discount_percentage * subtotal) / 100
          
        return total_bill