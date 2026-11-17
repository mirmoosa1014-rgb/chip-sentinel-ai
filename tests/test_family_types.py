import unittest
from chipsentinel.engine import alu
from chipsentinel.policy import table

class FamilyTypes(unittest.TestCase):
    def test_family_type_validation_cannot_be_bypassed_by_cache(self):
        for factory in (alu,table):
            for bad in (True,False,1.0,0.0):
                with self.subTest(factory=factory.__name__,bad=bad):
                    factory.cache_clear();factory(int(bad))
                    with self.assertRaises(ValueError):factory(bad)
                    self.assertIs(factory(int(bad)),factory(int(bad)))
