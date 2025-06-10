import unittest

def compute_trigger_alert(LigSignal_36):
    if LigSignal_36 > 26:
        return True
    else:
        return False
    
class TestComputeTriggerAlert(unittest.TestCase):

    def test_normal(self):
        self.assertTrue(compute_trigger_alert(27))

    def test_edge(self):
        self.assertFalse(compute_trigger_alert(26))

    def test_extreme(self):
        with self.assertRaises(TypeError):
            compute_trigger_alert("invalid_input")

if __name__ == "__main__":
    unittest.main()