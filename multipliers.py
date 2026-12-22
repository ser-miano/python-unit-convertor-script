def conversion_table():
    multipliers = {
        "WEIGHT": {"t": 1.0e+6, "kg": 1.0e+3, "g": 1.0, "cg": 1.0e-2, "mg": 1.0e-3, "ug": 1.0e-6, "lb": 453.592, "oz": 28.3495, "st": 6350.29, "ct": 0.2, "gr": 0.0647989, "ton_us": 907185.0},
        "LINEAR": {"km": 1.0e+3, "m": 1.0, "dm": 1.0e-1, "cm": 1.0e-2, "mm": 1.0e-3, "um": 1.0e-6, "nm": 1.0e-9, "mi": 1609.34, "yd": 0.9144, "ft": 0.3048, "in": 0.0254, "nmi": 1852.0, "au": 1.496e+11, "ly": 9.461e+15},
        "VOLUME": {"l": 1.0, "ml": 1.0e-3, "cl": 1.0e-2, "dl": 1.0e-1, "m3": 1.0e+3, "cm3": 1.0e-3, "ft3": 28.3168, "in3": 0.0163871, "gal": 3.78541, "qt": 0.946353, "pt": 0.473176, "cup": 0.236588, "floz": 0.0295735, "bbl": 158.987},
        "AREA": {"m2": 1.0, "cm2": 1.0e-4, "mm2": 1.0e-6, "km2": 1.0e+6, "ft2": 0.092903, "in2": 6.4516e-4, "yd2": 0.836127, "ha": 1.0e+4, "ac": 4046.86},
        "SPEED": {"m/s": 1.0, "km/h": 0.277778, "mi/h": 0.44704, "ft/s": 0.3048, "kn": 0.514444, "mach": 343.0, "c": 2.998e+8},
        "DIGITAL_STORAGE": {"B": 1.0, "KB": 1.0e+3, "MB": 1.0e+6, "GB": 1.0e+9, "TB": 1.0e+12, "PB": 1.0e+15, "EB": 1.0e+18, "KIB": 1024.0, "MIB": 1048576.0, "GIB": 1073741824.0},
        "TIME": {"s": 1.0, "ms": 1.0e-3, "us": 1.0e-6, "ns": 1.0e-9, "min": 60.0, "hr": 3600.0, "day": 86400.0, "wk": 604800.0, "yr": 3.1536e+7},
        "PRESSURE": {"pa": 1.0, "kpa": 1.0e+3, "mpa": 1.0e+6, "bar": 1.0e+5, "mbar": 100.0, "atm": 101325.0, "psi": 6894.76, "torr": 133.322},
        "ENERGY": {"j": 1.0, "kj": 1.0e+3, "mj": 1.0e+6, "kwh": 3.6e+6, "cal": 4.184, "kcal": 4184.0, "btu": 1055.06, "ev": 1.60218e-19}
    }
    units = {
        "WEIGHT": {"t": "tonnes", "kg": "kilograms", "g": "grams", "cg": "centigrams", "mg": "milligrams", "ug": "micrograms", "lb": "pounds", "oz": "ounces", "st": "stones", "ct": "carats", "gr": "grains", "ton_us": "US short tons"},
        "LINEAR": {"km": "kilometres", "m": "metres", "dm": "decimetres", "cm": "centimetres", "mm": "millimetres", "um": "micrometres", "nm": "nanometres", "mi": "miles", "yd": "yards", "ft": "feet", "in": "inches", "nmi": "nautical miles", "au": "astronomical units", "ly": "light-years"},
        "VOLUME": {"l": "litres", "ml": "millilitres", "cl": "centilitres", "dl": "decilitres", "m3": "cubic metres", "cm3": "cubic centimetres", "ft3": "cubic feet", "in3": "cubic inches", "gal": "US gallons", "qt": "US quarts", "pt": "US pints", "cup": "US cups", "floz": "fluid ounces", "bbl": "oil barrels"},
        "AREA": {"m2": "square metres", "cm2": "square centimetres", "mm2": "square millimetres", "km2": "square kilometres", "ft2": "square feet", "in2": "square inches", "yd2": "square yards", "ha": "hectares", "ac": "acres"},
        "SPEED": {"m/s": "metres per second", "km/h": "kilometres per hour", "mi/h": "miles per hour", "ft/s": "feet per second", "kn": "knots", "mach": "Mach (speed of sound)", "c": "speed of light"},
        "DIGITAL_STORAGE": {"B": "bytes", "KB": "kilobytes", "MB": "megabytes", "GB": "gigabytes", "TB": "terabytes", "PB": "petabytes", "EB": "exabytes", "KIB": "kibibytes", "MIB": "mebibytes", "GIB": "gibibytes"},
        "TIME": {"s": "seconds", "ms": "milliseconds", "us": "microseconds", "ns": "nanoseconds", "min": "minutes", "hr": "hours", "day": "days", "wk": "weeks", "yr": "years"},
        "PRESSURE": {"pa": "pascals", "kpa": "kilopascals", "mpa": "megapascals", "bar": "bars", "mbar": "millibars", "atm": "atmospheres", "psi": "pounds per square inch", "torr": "torr (mmHg)"},
        "ENERGY": {"j": "joules", "kj": "kilojoules", "mj": "megajoules", "kwh": "kilowatt-hours", "cal": "calories", "kcal": "kilocalories", "btu": "British thermal units", "ev": "electronvolts"},
        "TEMPERATURE": {"C": "Celsius", "F": "Fahrenheit", "K": "Kelvin"}
    }
    return multipliers, units