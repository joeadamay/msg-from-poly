coeffs = [
        72.0,
        -1194.5700160289805,
        3308.236718648734,
        -3535.713447201135,
        1998.4686139437613,
        -670.7403390168105,
        140.3498488999685,
        -18.42105419593915,
        1.4450386130442505,
        -0.055210397061671856,
        -0.0002491872268042817,
        9.839216099689484e-05,
        -2.4738957772368956e-06,
]

num_symbols = len(coeffs)
symbols = [' '] * num_symbols

for symbol_index in range(num_symbols):
    x = 1
    y = 0
    for coeff_index in range(num_symbols):
        y += coeffs[coeff_index] * x
        x *= symbol_index
    symbols[symbol_index] = chr(round(y))

message = ''.join(symbols)
print(message)
