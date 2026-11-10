import unittest
from chipsentinel.policy import vectors
class VectorBudget(unittest.TestCase):
 def test_invalid_counts_rejected(self):
  vectors(11,1)  # A cached integer request must not admit boolean aliases.
  for count in [-1,True,1.5,1025]:
   with self.subTest(count=count),self.assertRaises(ValueError):vectors(11,count)
 def test_unique_full_corpus_and_empty(self):
  self.assertEqual(len(set(vectors(11,1024))),1024);self.assertEqual(vectors(11,0),())
