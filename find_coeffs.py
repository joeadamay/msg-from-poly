import numpy as np
from numpy.polynomial import polynomial as P
import sys


# Find the polynomial that interpolates the (x, y) pairs.
def find_polynomial(x, y):
    # Create a square matrix of powers of x.
    x_mat = []
    for symbol_index in range(len(x)):
        row = [x[symbol_index] ** exponent for exponent in range(len(x))]
        x_mat.append(row)

    coefs = np.linalg.solve(np.array(x_mat), y)
    poly = P.Polynomial(coefs)
    return poly


def main():
    msg = sys.argv[1]
    msg_len = len(msg)

    if msg_len > 16:
        # There is an issue with number size and precision past 16 symbols.
        print('ERROR: The length of the message must be at most 16 symbols!')
        return

    x = range(msg_len)
    y = [ord(msg[i]) for i in x]

    poly = find_polynomial(x, y)

    print('Coefficients (from least to greatest degree):')
    for coef in poly:
        print(f'{coef},')

    y_out = poly(x)
    print('\nOutput Value:')
    print(y_out)
    print('\nNearest Message:')
    print(''.join([chr(round(c)) for c in y_out]))

if __name__ == '__main__':
    main()
