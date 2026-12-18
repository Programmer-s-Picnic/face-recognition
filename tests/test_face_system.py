import tempfile
import unittest
from pathlib import Path
from face_system import similarity, identify, load_database, save_database

class FaceSystemTests(unittest.TestCase):
    def setUp(self):
        self.database = {'A': {'name':'Volunteer A','embeddings':[[1,0,0],[.98,.02,0]]},
                         'B': {'name':'Volunteer B','embeddings':[[0,1,0]]}}

    def test_identical(self): self.assertAlmostEqual(similarity([1,2],[1,2]), 1, places=6)
    def test_zero(self): self.assertEqual(similarity([0,0],[1,0]), -1)
    def test_known(self): self.assertEqual(identify([1,0,0],self.database)[0], 'Volunteer A')
    def test_second(self): self.assertEqual(identify([0,1,0],self.database)[0], 'Volunteer B')
    def test_unknown(self): self.assertEqual(identify([0,0,1],self.database)[0], 'Unknown')
    def test_uncertain(self): self.assertEqual(identify([1,1,0],self.database)[0], 'Uncertain')
    def test_empty(self): self.assertEqual(identify([1,0,0],{}), ('Unknown',None))
    def test_store(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder)/'db.json'
            self.assertEqual(load_database(path),{})
            save_database(self.database,path)
            self.assertEqual(load_database(path),self.database)

if __name__ == '__main__': unittest.main()
