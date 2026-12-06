# C4 - Loaded Voltage Divider: returns unloaded and loaded output voltage
# when load rl is connected in parallel with r2
def loaded_divider(vs, r1, r2, rl):
    # unloaded (theoretical) output
    v_unloaded = vs * r2 / (r1 + r2)
    # r2 in parallel with load
    r_parallel = (r2 * rl) / (r2 + rl)
    # loaded (actual) output
    v_loaded = vs * r_parallel / (r1 + r_parallel)
    return (round(v_unloaded, 2), round(v_loaded, 2))
print("loaded_divider(12, 1000, 1000, 500) ->", loaded_divider(12, 1000, 1000, 500))
