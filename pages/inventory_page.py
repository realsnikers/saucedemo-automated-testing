from playwright.sync_api import Page, expect


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page

    def add_product_to_cart(self, product_name: str):
        product = self.page.locator(
            ".inventory_item"
        ).filter(has_text=product_name)

        product.get_by_role(
            "button", name="Add to cart"
        ).click()

    def expect_cart_badge(self, quantity: str):
        expect(
            self.page.locator(".shopping_cart_badge")
        ).to_have_text(quantity)

    def open_cart(self):
        self.page.locator(".shopping_cart_link").click()