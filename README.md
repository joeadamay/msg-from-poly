# What Is This?

This is a useless method to encode a message into a polynomial, then decode it
by evaluating the polynomial.

# Usage

To create a polynomial, run

`python3 find_coeffs.py 'YOUR_MESSAGE_HERE'`

Note that your message can't be longer than 16 symbols.  I ran into an issue
with both really big integers and the limitations of floating-point precision
beyond 16 symbols.

To produce your message from the polynomial, copy the coefficients from the
output of `find_coeffs.py` into the list called `coeffs` in `hello_world.py`.

# How It Works

The coefficients of the polynomial are found by solving a system of linear
equations, i.e.

> c0 * x0^0 + c1 * x0^1 + ... = msg[0]  
> c0 * x1^0 + c1 * x1^1 + ... = msg[1]  
>                .  
>                .  
>                .  

To get your message back, plug the index of each character into the polynomial.
For example, to get the "F" from "Señor Frowg", you would evaluate the
expression

`c0 * (6)^0 + c0 * (6)^1 + ...`,

then round it to the nearest integer, and convert that number to a character.
This system definitely works for ASCII text, and seems to work for Unicode.
