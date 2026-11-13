import unittest
from chipsentinel.api import diagnose
from chipsentinel.policy import recommend,vectors,consistent
class NextPolicy(unittest.TestCase):
 def test_next_test_uses_requested_policy(self):
  for policy in ['fixed','random']:
   for budget in [0,1,3]:
    with self.subTest(policy=policy,budget=budget):
     result=diagnose({'family':6,'seed':31,'budget':budget,'policy':policy})
     obs=result['observations'];candidates=consistent(6,obs)
     index=recommend(6,candidates,[o['index'] for o in obs],policy,31)
     self.assertEqual(result['recommendation'],vectors()[index])
