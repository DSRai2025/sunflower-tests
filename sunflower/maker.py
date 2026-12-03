from time import sleep
from tqdm import tqdm
from shutil import copyfile
from sunflower.fibonacci import fibonacci
from sunflower.drawer import draw

# the delay is there to create the impression of 
# a more complex algorithm.
delay = 1

def make_sunflower(rank):
    print("Starting sunflower generation.")
    sleep(delay)
    fibonacci(rank)
    pbar = tqdm(range(1000))
    for i in pbar:
        sleep(delay/10000)
        pbar.set_description("Creating Fibonacci sequence")
    pbar = tqdm(range(1000))
    for i in pbar:
        sleep(delay/500)
        pbar.set_description("Adding Seeds")
    pbar = tqdm(range(1000))
    for i in pbar:
        sleep(delay/500)
        pbar.set_description("Creating petals")
    sunflower = draw(rank)
    print("Sunflower complete.")
    return sunflower
