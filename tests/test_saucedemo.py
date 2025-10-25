from utils.pages import LoginPage, InventoryPage, CartPage


def test_login_and_inventory(driver):
    login = LoginPage(driver)
    login.load()
    login.login('standard_user', 'secret_sauce')


    inv = InventoryPage(driver)
# validar redireccion /inventory.html mediante título y url
    assert 'inventory' in driver.current_url
    assert inv.title_text() in ('Products', 'Swag Labs', 'PRODUCTS', 'Products/Swag Labs') or 'Products' in inv.title_text()


# validar que haya al menos un producto y listar primero
    assert inv.has_products()
    name, price = inv.first_product_info()
    assert name != ''
    assert price.startswith('$')




def test_add_to_cart_and_verify(driver):
# asumimos que partimos desde la página de inventario (tests independientes)
    login = LoginPage(driver)
    login.load()
    login.login('standard_user', 'secret_sauce')


    inv = InventoryPage(driver)
    inv.add_first_product()
    assert inv.cart_count() == 1
    inv.go_to_cart()


    cart = CartPage(driver)
    assert cart.has_item()