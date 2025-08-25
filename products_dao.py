from sql_connection import get_sql_connection
from logging_config import logger
def get_all_products(connection):
    try:
        logger.info("Entering get_all_products method")

        cursor = connection.cursor()
        query = """
            SELECT products.product_id, products.name, products.uom_id, 
                   products.price_per_unit, uom.uom_name 
            FROM products 
            INNER JOIN uom ON products.uom_id = uom.uom_id
        """
        cursor.execute(query)

        response = []
        for (product_id, name, uom_id, price_per_unit, uom_name) in cursor:
            response.append({
                'product_id': product_id,
                'name': name,
                'uom_id': uom_id,
                'price_per_unit': price_per_unit,
                'uom_name': uom_name
            })

        logger.info("Successfully got all products.")
        return response

    except Exception as e:
        logger.error(f"Error while fetching products: {e}", exc_info=True)
        return []

    

def insert_new_product(connection, product):
    try:
        logger.info("Entering insert_new_product method")

        cursor = connection.cursor()
        query = """
            INSERT INTO products (name, uom_id, price_per_unit) 
            VALUES (%s, %s, %s)
        """
        data = (
            product['product_name'], 
            product['uom_id'], 
            product['price_per_unit']
        )

        cursor.execute(query, data)
        connection.commit()

        logger.info(f"Product inserted successfully. Last row ID: {cursor.lastrowid}")
        return cursor.lastrowid

    except Exception as e:
        logger.error(f"Error inserting product: {e}", exc_info=True)
        connection.rollback()
        return None


def delete_product(connection, product_id):
    try:
        cursor = connection.cursor()
        query = "DELETE FROM products WHERE product_id = %s"
        cursor.execute(query, (product_id,))
        connection.commit()

        logger.info(f"Product {product_id} deleted successfully.")
        return cursor.rowcount   # number of rows deleted

    except Exception as e:
        logger.error(f"Error deleting product {product_id}: {e}", exc_info=True)
        connection.rollback()
        return None

if __name__ == '__main__':
    connection = get_sql_connection()
    # print(get_all_products(connection))
    print(insert_new_product(connection, {
        'product_name': 'potatoes',
        'uom_id': '1',
        'price_per_unit': 10
    }))
