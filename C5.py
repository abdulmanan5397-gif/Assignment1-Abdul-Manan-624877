# C5 - Star-Delta Transformation: converts star (Y) resistors Ra, Rb, Rc
# into the equivalent delta resistors Rab, Rbc, Rca
def star_to_delta(ra, rb, rc):
    numerator = ra * rb + rb * rc + rc * ra   # computed once
    rab = numerator / rc
    rbc = numerator / ra
    rca = numerator / rb
    return (round(rab, 2), round(rbc, 2), round(rca, 2))
print("star_to_delta(10, 20, 30) ->", star_to_delta(10, 20, 30))
