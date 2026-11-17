import unittest
from chipsentinel.policy import episode

class EpisodeBounds(unittest.TestCase):
    def test_invalid_episode_parameters(self):
        for field,value in [('fault_index',-1),('fault_index',True),('budget',-1),('budget',True),('budget',49),('seed',True)]:
            with self.subTest(field=field,value=value):
                args=dict(family=0,fault_index=0,budget=2,seed=0);args[field]=value
                with self.assertRaises(ValueError):episode(**args)
    def test_all_available_vectors_used_once(self):
        obs,_=episode(0,0,48,'fixed',0)
        self.assertEqual(len(obs),48);self.assertEqual(len({o['index'] for o in obs}),48)
