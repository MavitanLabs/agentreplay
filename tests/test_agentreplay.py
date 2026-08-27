import tempfile, json, unittest
from agentreplay.core import events, compare
class ReplayTests(unittest.TestCase):
    def files(self):
        out=[]
        for ev in [[{"type":"step"}],[{"type":"step"},{"type":"tool"}]]:
            f=tempfile.NamedTemporaryFile(mode="w",delete=False); f.write(json.dumps({"run_id":"x","events":ev})+"\n"); f.close(); out.append(f.name)
        return out
    def test_events(self): self.assertEqual(len(events(self.files()[0])),1)
    def test_compare(self): self.assertEqual(compare(*self.files())["delta"],1)
if __name__ == "__main__": unittest.main()
