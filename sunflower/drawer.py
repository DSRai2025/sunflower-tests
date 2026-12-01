def draw (rank):
    with open("sunflower/data/data.dat", "r") as filein:
        sunflower = filein.read()
    size = 64
    if int(rank) > 0:
        size = size + 32 * int(rank)
    sunflower = sunflower.replace("size", str(size))
    return sunflower
