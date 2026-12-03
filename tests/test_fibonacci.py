from sunflower.fibonacci import fibonacci
import pytest


def test_fib_1():
    assert(fibonacci(1)==1)

def test_fib_10():
    test_entries = [0,1,2,3,4,10]
    expected_values = [0, 1, 1, 2, 3, 55]
    output_vals = []
    for i in range(len(test_entries)):
        output_vals.append(fibonacci(test_entries[i]))
    assert(output_vals == expected_values)

#def test_neg():
#    with pytest.raises(ValueError, match = 'cannot have negative value'):
#        fibonacci(-3)

def test_float():
    with pytest.raises(ValueError, match = 'only integers please'):
        fibonacci(1.2)

    



