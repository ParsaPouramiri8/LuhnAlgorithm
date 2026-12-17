# LuhnAlgorithm

A small Python program that checks the **Luhn checksum** of a 16-digit number. It runs offline with the Python 3 standard library and accepts both English and Persian digits.

**Can one digit catch a typo?** Change the last digit in the first example and watch the result flip.

```text
Enter a 16-digit test number: 4242424242424242
YES

Enter a 16-digit test number: 4242424242424243
NO
```

[History](#history) · [Run the program](#run-the-program) · [Worked example](#worked-example) · [Tests](#tests)

## History

Before this calculation fit into a few lines of Python, Hans Peter Luhn designed a device that people could operate by hand. The problem was practical. Someone copying a long identification number could easily mistype a digit. Could a clerk spot that error using only the digits on the page?

On **January 6, 1954**, Luhn filed a US patent application for *Computer for Verifying Numbers*. His design used movable belts with printed digits. A user could calculate a check digit for a new number or verify a number that already carried one. The patent was assigned to IBM and granted on **August 23, 1960**, as **US 2,950,048**.

The [original patent and drawings](https://patents.google.com/patent/US2950048A/en) show how the device encoded arithmetic in the placement of digits. In this Python version, a loop performs the alternating calculation and the remainder operator checks the result.

Today the method is also called **Mod 10**. Payment card numbers are a familiar application. The 16-digit limit is a choice made for this project. The underlying algorithm also works with other lengths.

## Run the program

Open a terminal in the project directory. On Windows, run

```powershell
py luhn.py
```

On macOS or Linux, run `python3 luhn.py`. No packages are required.

Enter **16 decimal digits** without spaces or hyphens. Use test data only. The terminal displays what you type.

| Input | Output | Meaning |
| --- | --- | --- |
| `4242424242424242` | `YES` | The checksum passes. |
| `1234123412341234` | `NO` | The checksum fails. |
| `۴۲۴۲۴۲۴۲۴۲۴۲۴۲۴۲` | `YES` | Persian digits work too. |
| `1234` | `Invalid Input` | The length or format is wrong. |

## Worked example

Take `1234123412341234`. Starting at the right, leave the final check digit unchanged and double every second digit moving left. For a 16-digit string, this means doubling Python indices 0, 2, 4, …, 14.

The same four digits repeat four times, so we can calculate one block by hand.

| Python index | 0 | 1 | 2 | 3 |
| --- | ---: | ---: | ---: | ---: |
| Original digit | 1 | 2 | 3 | 4 |
| Multiplier | 2 | 1 | 2 | 1 |
| Contribution | 2 | 2 | 6 | 4 |

Each block adds up to 14. Four blocks give 56. Since `56 % 10` is 6, the program prints **NO**.

### Why subtract 9?

Doubling 7 gives 14. Adding its digits gives 5, exactly the same as subtracting 9 from 14. Every two-digit result here lies between 10 and 18, so it has the form `10 + x`. Its digit sum is `1 + x`, which is exactly 9 less.

### What can slip through?

Every single-digit substitution changes the checksum. Most swaps of adjacent digits also change it. One exception is **09 ↔ 90**. Doubling zero leaves zero, and doubling nine gives 18, which reduces back to nine. Either order contributes 9.

A passing result says nothing about whether a bank issued a card, whether it is active, or who owns it. This program makes no network requests and saves no input.

## Tests

Run the seven tests from the project directory.

```powershell
py -m unittest -v
```

On macOS or Linux, use `python3 -m unittest -v`. The suite includes all 144 possible single-digit substitutions of one passing example, the 09/90 exception, Persian digits, malformed input and the subtraction shortcut.

## Code guide

- [luhn.py](luhn.py) contains the reusable `check_luhn(number)` function and the terminal prompt. Importing the function skips the prompt.
- [test_luhn.py](test_luhn.py) contains the tests. Try changing `digit -= 9` to `digit -= 8` locally and see which tests catch the mistake.

For an input of length *n*, the checksum loop takes **O(n)** time and **O(1)** extra space. It keeps a running total without building lists.

## Further reading

- [Hans P. Luhn, Computer for Verifying Numbers](https://patents.google.com/patent/US2950048A/en) — patent text and mechanical drawings.
- [Baeldung, Algorithm to Identify and Validate a Credit Card Number](https://www.baeldung.com/java-validate-cc-number) — another implementation and the limits of checksum validation.
