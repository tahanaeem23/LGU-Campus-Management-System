import unittest
from graph.graph import Graph
from algorithms.ucs import ucs
from algorithms.greedy import greedy_best_first

class AssignmentAlgorithmTests(unittest.TestCase):
    def setUp(self):
        self.g=Graph()
        for name,xy in [("A",(0,0)),("B",(1,0)),("C",(0,1)),("D",(2,0))]: self.g.add_location(name,xy)
        self.g.add_path("A","B",2,1); self.g.add_path("B","D",2,1)
        self.g.add_path("A","C",1,1); self.g.add_path("C","D",10,1)
    def test_ucs_finds_lowest_cost(self):
        r=ucs(self.g,"A","D","distance"); self.assertEqual(r["path"],["A","B","D"]); self.assertEqual(r["cost"],4)
    def test_greedy_returns_valid_route(self):
        r=greedy_best_first(self.g,"A","D"); self.assertEqual(r["path"][0],"A"); self.assertEqual(r["path"][-1],"D")
if __name__=="__main__": unittest.main()
