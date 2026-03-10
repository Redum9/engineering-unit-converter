class PressureConverter:

    FACTORS = {
        "pa" : 1.0,
        "bar" : 100000.0,
        "atm" : 101325.0,
        "psi" : 6894.76
    }

    @staticmethod
    def convert(value, from_unit, to_unit):
        if from_unit not in PressureConverter.FACTORS or to_unit not in PressureConverter.FACTORS:
            raise ValueError("Невідома одиниця виміру.")
        
        base_value = value * PressureConverter.FACTORS[from_unit]
        return base_value / PressureConverter.FACTORS[to_unit]
