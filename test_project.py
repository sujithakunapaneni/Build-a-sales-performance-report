import unittest
from data import clean
from predict import fit, mae

P = [{"product_id": "P01", "product": "Pen", "category": "Stationery"}]
def sale(**kw):
    return {"sale_id": "S1", "date": "2026-01-01", "product_id": "P01", "region": "North",
            "unit_price": "10", "quantity": "2", **kw}

class Tests(unittest.TestCase):
    def bad(self, sales, products=P):
        with self.assertRaises(ValueError):
            clean(sales, products)
    def test_single_row(self): self.assertEqual(clean([sale()], P)[0]["revenue"], 20)
    def test_zero_quantity(self): self.assertEqual(clean([sale(quantity="0")], P)[0]["revenue"], 0)
    def test_empty(self): self.bad([])
    def test_negative_price(self): self.bad([sale(unit_price="-1")])
    def test_zero_price(self): self.bad([sale(unit_price="0")])
    def test_negative_quantity(self): self.bad([sale(quantity="-1")])
    def test_duplicate_sale(self): self.bad([sale(), sale()])
    def test_duplicate_product(self): self.bad([sale()], P + P)
    def test_unknown_product(self): self.bad([sale(product_id="X")])
    def test_fit_known_line(self): self.assertEqual(fit([1, 2, 3], [3, 5, 7]), (2, 1))
    def test_fit_too_small(self):
        with self.assertRaises(ValueError): fit([1], [1])
    def test_mae(self): self.assertEqual(mae([1, 3], [2, 1]), 1.5)

if __name__ == "__main__":
    unittest.main()
