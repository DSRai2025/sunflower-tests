from sunflower.maker import make_sunflower
from pathlib import Path
def test_end_to_end():
    generator = make_sunflower(0) 
    path = Path("./tests/data/sunflower-expected.svg")
    assert path.exists(), f'{path} does not exist'    
        # expected = open("./tests/data/sunflower-expected.svg", 'r').open()
    with open(path, 'r') as f:
        expected = f.read()
    assert(generator==expected), 'SVGs are not equal'



