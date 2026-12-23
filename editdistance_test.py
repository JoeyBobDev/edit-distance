from editdistance import Overwrite, Insert, Delete, Edit, brute_force_edit, dynamic_edit, apply_edit

def test_basic():
    for s, t in [("kitten", "sitting"), ("abc", "abd"), ("", "abc"), ("abc", ""), ("same", "same")]:
        e_dyn = dynamic_edit(s, t)
        res_dyn = apply_edit(s, e_dyn.operations)
        assert res_dyn == t, f"Dynamic failed: '{s}' -> '{t}', got '{res_dyn}' with {e_dyn}"
        print(f"Dynamic '{s}' -> '{t}': OK ({len(e_dyn)} ops)")

    # Brute force only on very short strings
    for s, t in [("abc", "abd"), ("", "ab"), ("ab", "")]:
        alphabet = "abcd"
        e_bf = brute_force_edit(alphabet, s, t)
        res_bf = apply_edit(s, e_bf.operations)
        assert res_bf == t, f"Brute force failed: '{s}' -> '{t}', got '{res_bf}' with {e_bf}"
        print(f"Brute force '{s}' -> '{t}': OK ({len(e_bf)} ops)")

    print("All tests passed!")

if __name__ == "__main__":
    test_basic()