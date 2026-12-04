# File: dictionary_test.py 

targets = {"Polaris": {"RA": 12, "Spectral Type": "M"}, "Betelgeuse": {"RA": 14, "Spectral Type": "O"}}

def spec_types():
    for star in targets:
        for value in targets[star]: 
            # print(value)
            if value == "Spectral Type":
                spec_type = targets[star][value]
                print(f"{star} has spectral type: {spec_type}")

spec_types()
