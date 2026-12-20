# Check-VS-Find

A experimental code that is meant to prove that checking one answer will always take about the same time no matter the scale of the problem.

## Goals

The goal of this repository and this experiment is to prove that the time that a computer takes on verifying an answer will always stay very similar no matter the scale of the problem and that brute-forcing systems do not work for larger scale problems (like chess, that has more possible games than atoms in the observable universe).

## Experimentation and use of code

The code provided in this repo is meant to prove the goals mentioned (even though they are already mostly proven, it's a nice project to work on).
The code shows a code N digits long that the machine brute-forces to find the correct code (this is not a cybersecurity tool) and measures the time of both:

1. Verifying that a code is incorrect or correct (verifying)
2. Brute-forcing into the correct code (finding)

It also keeps track of the tries that the computer had to make until reaching the correct code.
After the code runs, it shows the data mentioned above so that it can be analyzed.

## Results and analysis

| N | Possible codes | Avg. tries | Avg. verify time (s) | Avg. find time (s) |
|---|----------------|------------|----------------------|--------------------|
| 1 | 10             | 7          | 0.0000005            | 0.0000055          |
| 2 | 100            | 59         | 0.0000004            | 0.000042           |
| 3 | 1,000          | 454        | 0.0000004            | 0.00028            |
| 4 | 10,000         | 6,527      | 0.0000005            | 0.0043             |
| 5 | 100,000        | 46,023     | 0.0000005            | 0.028              |
| 6 | 1,000,000      | 545,523    | 0.0000005            | 0.23               |
| 7 | 10,000,000     | 3,722,865  | 0.0000004            | 1.28               |
| 8 | 100,000,000    | 23,333,413 | 0.0000005            | 7.79               |

The table above shows the following:
- **N:** the number of digits in the code.
- **Possible codes:** the number of possible combinations, which is 10 ** N.
- **Avg. tries:** the average number of tries the machine needed to find the correct code.
- **Avg. verify time:** the average time the machine took to check whether a code was correct or incorrect.
- **Avg. find time:** the average time the machine took to brute-force the correct code.

Based on these results, we can confirm and prove that the time a machine takes on verifying something will always stay very similar no matter the scale of the problem, and on the contrary the time a machine takes on finding the answer does increase when the scale of the problem increases.

This also proves that brute-forcing does not work on larger scale problems as of today. For example, if we tried to brute-force all the possible games in chess (about 10 to the power of 120) to find the best ones and "solve" chess, computers would take approximately 10 to the power of 103 years calculating on a modern daily-use computer, a lot more than the expected lifetime of the universe.

## Conclusion

The experiments run on my computer prove that guessing one by one (brute-forcing) does not work on large-scale problems like chess. However, you can use the code in this repo to run your own experiments and prove it yourself. The things that were proven in this repo were already proven by other scientists before me, this is just a different way of showing and experimenting the proof.

## Extras

Use of AI:
AI did not write any of the code provided nor did it write this README.md. However, it did help to find grammatical errors in this document, guide while writing code, fact-check everything and translate the code from Spanish to English for better understanding to the public.

Creator of the proof mentioned:
I do not know who exactly discovered the proofs mentioned in this repo, however, this is not something that is new and this proof had been proven before by other people. This is simply a different way of approaching the proof.

Credits: Thanks a lot to Sabir Hussain and not a cow from the Discord "Whaledev" for giving me feedback to continue and upgrade the project!

