import unittest
from chipsentinel.policy import consistent
class ObservationIndices(unittest.TestCase):
 def test_invalid_observation_indices_rejected(self):
  for index in [-1,True,1.0,48]:
   with self.subTest(index=index),self.assertRaises(ValueError):consistent(0,[{'index':index,'observed':0}])
 def test_invalid_output_rejected(self):
  for value in [-1,16,True,1.0]:
   with self.subTest(value=value),self.assertRaises(ValueError):consistent(0,[{'index':0,'observed':value}])
