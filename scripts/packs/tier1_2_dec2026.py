#!/usr/bin/env python3
"""
December 2026 content pack: Tiers 1 and 2 (the free tier) — 75 questions.

Each concept goes from 3 practice questions to 6. These are the tiers every
new user tries before deciding whether to subscribe.

Run from the repo root:
    python3 scripts/packs/tier1_2_dec2026.py --verify   # check only
    python3 scripts/packs/tier1_2_dec2026.py            # check, then inject
"""
import math
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from packlib import inject, verify  # noqa: E402

M = "−"  # minus sign used throughout the data files


def Q(question, notation, answer, choices, explanation):
    """answerIndex is derived from the answer's position, so it cannot be wrong."""
    assert answer in choices, f"answer {answer!r} not among choices for: {question}"
    return dict(question=question, mathNotation=notation, answer=answer,
                choices=choices, answerIndex=choices.index(answer), explanation=explanation)


TIER1 = {
    "t1-fractions-intro": [
        Q("A pizza is cut into 8 equal slices and 3 are eaten. What fraction of the pizza is left?",
          "8 − 3 = ? slices left of 8", "5/8", ["3/8", "8/5", "5/3", "5/8"],
          "The whole has 8 equal slices. 3 eaten leaves 8 − 3 = 5, so 5/8 remains. The bottom number stays 8 because the size of each slice has not changed — only how many you have."),
        Q("Which fraction is equal to one whole?", "? = 1", "6/6", ["6/6", "1/6", "6/1", "0/6"],
          "6/6 means 6 pieces out of 6 — every piece of the whole. Any fraction with the same top and bottom equals 1. 6/1 is six whole things, not one."),
        Q("A number line from 0 to 1 is split into 5 equal parts. A point sits 3 marks to the right of 0. What fraction is it?",
          "3 steps of 1/5", "3/5", ["3/8", "5/3", "3/5", "1/3"],
          "Five equal parts means each step is 1/5. Three steps from 0 is 3 × 1/5 = 3/5. A fraction is a number with its own place on the number line, not just a piece of a pie."),
    ],
    "t1-equivalent-fractions": [
        Q("Which fraction is NOT equivalent to 1/2?", "compare with 1/2", "3/5", ["2/4", "3/6", "3/5", "5/10"],
          "In 2/4, 3/6 and 5/10 the top is exactly half the bottom. In 3/5, 3 is more than half of 5, so 3/5 is a little larger than 1/2."),
        Q("Fill in the blank: 3/4 = ?/20", "4 × 5 = 20", "15", ["12", "15", "16", "5"],
          "4 was multiplied by 5 to make 20, so multiply the top by 5 too: 3 × 5 = 15. Multiplying top and bottom by the same number is multiplying by 5/5, which is 1 — the value stays the same."),
        Q("Simplify 15/25 to lowest terms.", "15/25 = ?", "3/5", ["5/3", "1/5", "3/25", "3/5"],
          "The greatest number that divides both 15 and 25 is 5. 15 ÷ 5 = 3 and 25 ÷ 5 = 5, so 15/25 = 3/5. Dividing top and bottom by the same number keeps the value the same."),
    ],
    "t1-adding-fractions": [
        Q("What is 5/6 − 1/6?", "5/6 − 1/6 = ?", "2/3", ["4/12", "2/3", "5/6", "4/0"],
          "The denominators match, so subtract the tops: 5 − 1 = 4, giving 4/6, which simplifies to 2/3. Subtracting the bottoms too (4/0) is the classic error — the bottom names the size of the pieces, and that doesn't change."),
        Q("What is 1/4 + 1/6?", "3/12 + 2/12 = ?", "5/12", ["2/10", "1/5", "5/12", "2/24"],
          "Rename both with the common denominator 12: 1/4 = 3/12 and 1/6 = 2/12, so the sum is 5/12. Adding tops and bottoms (2/10) would make the answer smaller than 1/4 alone, which can't be right."),
        Q("A recipe needs 2/3 cup of milk. You have 1/2 cup. How much more do you need?",
          "2/3 − 1/2 = ?", "1/6 cup", ["1/3 cup", "1/5 cup", "7/6 cup", "1/6 cup"],
          "Find 2/3 − 1/2. Over 6: 4/6 − 3/6 = 1/6 cup. 7/6 cup is what you'd get by adding instead of finding the difference."),
    ],
    "t1-multiplying-fractions": [
        Q("What is 3/5 × 10?", "3/5 × 10/1 = ?", "6", ["30/50", "6", "13/5", "3/50"],
          "Write 10 as 10/1: 3/5 × 10/1 = 30/5 = 6. Or think of it as taking 3/5 of 10 — split 10 into 5 groups of 2 and take 3 of them: 6."),
        Q("What is 2/3 ÷ 4?", "2/3 × 1/4 = ?", "1/6", ["1/6", "8/3", "3/8", "6"],
          "Dividing by 4 is the same as multiplying by 1/4: 2/3 × 1/4 = 2/12 = 1/6. Splitting two-thirds into 4 equal parts makes each part smaller, so the answer must be less than 2/3."),
        Q("How many 1/3-cup scoops are in 2 cups?", "2 ÷ 1/3 = ?", "6", ["2/3", "5", "6", "3"],
          "Each cup holds 3 scoops, so 2 cups hold 6. In symbols, 2 ÷ 1/3 = 2 × 3 = 6. Dividing by a fraction smaller than 1 gives a bigger answer."),
    ],
    "t1-ratios": [
        Q("A class has 12 girls and 18 boys. What is the ratio of girls to boys in simplest form?",
          "12 : 18 = ?", "2:3", ["3:2", "12:30", "2:3", "2:5"],
          "Divide both numbers by their greatest common factor, 6: 12:18 = 2:3. Order matters — girls come first because the question asks for girls to boys. 2:5 would compare girls to the whole class."),
        Q("A printer prints 90 pages in 3 minutes. How many pages does it print per minute?",
          "90 ÷ 3 = ?", "30", ["270", "30", "93", "87"],
          "A unit rate is the amount for one unit — here, one minute: 90 ÷ 3 = 30 pages per minute. With the unit rate you can predict any time: 10 minutes would be 300 pages."),
        Q("Lemonade uses 2 cups of mix for every 6 cups of water. How much mix do you need for 15 cups of water?",
          "2 : 6 = ? : 15", "5 cups", ["3 cups", "6 cups", "45 cups", "5 cups"],
          "2 to 6 simplifies to 1 cup of mix per 3 cups of water. 15 cups of water is 5 groups of 3, so you need 5 cups of mix. Keeping the ratio the same keeps the taste the same."),
    ],
    "t1-percentages": [
        Q("What is 25% of 80?", "25% = 1/4", "20", ["20", "25", "40", "32"],
          "25% means 25 per 100, which is 1/4. One quarter of 80 is 20. Knowing 50% = 1/2, 25% = 1/4 and 10% = 1/10 turns many percent problems into mental math."),
        Q("Write 3/4 as a percent.", "3/4 = ?/100", "75%", ["34%", "0.75%", "75%", "43%"],
          "Percent means out of 100: 3/4 = 75/100 = 75%. 0.75% would be less than one percent — the decimal 0.75 becomes 75% when multiplied by 100."),
        Q("A $40 shirt is 30% off. What is the sale price?", "$40 − 30% of $40", "$28", ["$12", "$10", "$37", "$28"],
          "30% of $40 is $12 — that's the discount. $40 − $12 = $28. Faster: you pay 70% of the price, and 70% of $40 is $28. $12 is what you save, not what you pay."),
    ],
    "t1-negative-numbers": [
        Q("What is 4 − 9?", "4 − 9 = ?", f"{M}5", ["5", f"{M}5", "13", f"{M}13"],
          f"Start at 4 on the number line and move 9 to the left. Four steps reach 0, and five more land on {M}5. Subtracting a larger number from a smaller one always gives a negative."),
        Q(f"What is {M}6 − ({M}2)?", f"{M}6 − ({M}2) = {M}6 + 2", f"{M}4", [f"{M}8", "8", f"{M}4", "4"],
          f"Subtracting a negative is the same as adding its opposite: {M}6 + 2 = {M}4. Taking away a debt of 2 leaves you better off, so the answer is to the right of {M}6."),
        Q(f"The temperature is {M}3°F and rises 8 degrees. What is the new temperature?",
          f"{M}3 + 8 = ?", "5°F", ["5°F", f"{M}11°F", "11°F", f"{M}5°F"],
          f"Rising means adding: {M}3 + 8 = 5. On a thermometer, 3 degrees gets you back to 0, and 5 more takes you to 5°F."),
    ],
    "t1-order-of-operations": [
        Q("What is 18 − 6 ÷ 3?", "18 − 6 ÷ 3 = ?", "16", ["4", "16", "12", "2"],
          "Divide before subtracting: 6 ÷ 3 = 2, then 18 − 2 = 16. Working left to right without the rule gives 12 ÷ 3 = 4 — the most common mistake."),
        Q("What is 3 × (2 + 4)²?", "3 × (2 + 4)² = ?", "108", ["54", "324", "108", "22"],
          "Parentheses first: 2 + 4 = 6. Then the exponent: 6² = 36. Then multiply: 3 × 36 = 108. Multiplying before squaring (18² = 324) breaks the order — exponents come before multiplication."),
        Q("What is 10 − 2 × 3 + 1?", "10 − 2 × 3 + 1 = ?", "5", ["25", "3", "7", "5"],
          "Multiply first: 2 × 3 = 6. Then add and subtract from left to right: 10 − 6 = 4, then 4 + 1 = 5. Doing 6 + 1 first (giving 10 − 7 = 3) ignores the left-to-right rule."),
    ],
    "t1-ordering-fractions": [
        Q("Which is greater: 5/8 or 3/5?", "25/40 vs 24/40", "5/8", ["3/5", "5/8", "They are equal", "Cannot tell"],
          "Use a common denominator of 40: 5/8 = 25/40 and 3/5 = 24/40, so 5/8 is greater — just barely. Cross-multiplying gives the same check: 5 × 5 = 25 versus 3 × 8 = 24."),
        Q("Order from greatest to least: 2/3, 3/4, 1/2.", "9/12, 8/12, 6/12", "3/4 > 2/3 > 1/2",
          ["3/4 > 2/3 > 1/2", "2/3 > 3/4 > 1/2", "1/2 > 2/3 > 3/4", "3/4 > 1/2 > 2/3"],
          "Over 12: 3/4 = 9/12, 2/3 = 8/12, 1/2 = 6/12. So 3/4 > 2/3 > 1/2. Each of the first two is one piece short of a whole, and the piece missing from 3/4 is the smaller one."),
        Q("Which fraction is closest to 1/2?", "compare each with 1/2", "4/9", ["1/5", "7/8", "1/10", "4/9"],
          "Half of 9 is 4.5, so 4/9 is just under 1/2 — off by only 1/18. The others are far away: 1/5 and 1/10 are near 0, and 7/8 is near 1."),
    ],
    "t1-mixed-numbers": [
        Q("Convert 2 3/5 to an improper fraction.", "2 × 5 + 3 = ?", "13/5", ["13/5", "6/5", "23/5", "10/5"],
          "Two wholes are 10 fifths. Add the 3 fifths: 10/5 + 3/5 = 13/5. Shortcut: 2 × 5 + 3 = 13, over 5."),
        Q("Convert 17/3 to a mixed number.", "17 ÷ 3 = 5 R 2", "5 2/3", ["5 1/3", "5 2/3", "6 1/3", "3 2/5"],
          "3 goes into 17 five times (15) with 2 left over. So 17/3 = 5 2/3 — five wholes and two-thirds of another."),
        Q("Subtract: 4 1/4 − 1 3/4", "17/4 − 7/4 = ?", "2 1/2", ["3 1/2", "3", "2 1/2", "2 3/4"],
          "You can't take 3/4 from 1/4, so convert: 17/4 − 7/4 = 10/4 = 2 2/4 = 2 1/2. The 3 1/2 distractor comes from subtracting the fractions the wrong way round (3/4 − 1/4)."),
    ],
    "t1-decimals-intro": [
        Q("Convert 7/20 to a decimal.", "7/20 = ?/100", "0.35", ["0.72", "0.7", "3.5", "0.35"],
          "Rewrite with a denominator of 100: 7/20 = 35/100 = 0.35. You can also divide 7 by 20. Either way it is 35 hundredths."),
        Q("What is 0.6 + 0.25?", "0.60 + 0.25 = ?", "0.85", ["0.31", "0.85", "0.625", "8.5"],
          "Line up the decimal points: 0.60 + 0.25 = 0.85. Adding 6 + 25 to get 0.31 ignores place value — 0.6 means 6 tenths, which is 60 hundredths."),
        Q("Which fraction is equal to 0.4?", "0.4 = 4/10", "2/5", ["1/4", "4/100", "2/5", "4/5"],
          "0.4 = 4/10, which simplifies to 2/5. 4/100 would be 0.04 — a digit's place, not just the digit, sets its value."),
    ],
    "t1-factors-multiples": [
        Q("Which number is a multiple of 7?", "7 × ? = ", "63", ["27", "63", "47", "17"],
          "63 = 7 × 9, so it's a multiple of 7. A multiple is what you get by multiplying; a factor divides in evenly. 7 is a factor of 63, and 63 is a multiple of 7."),
        Q("How many factors does 12 have?", "1 × 12, 2 × 6, 3 × 4", "6", ["4", "5", "6", "12"],
          "Pair them up: 1 × 12, 2 × 6, 3 × 4. That gives six factors: 1, 2, 3, 4, 6, 12. Listing them in pairs makes sure none get missed."),
        Q("Which number is NOT prime?", "check for other factors", "21", ["21", "13", "19", "23"],
          "21 = 3 × 7, so it has factors besides 1 and itself. 13, 19 and 23 can only be divided evenly by 1 and themselves. Odd numbers are not automatically prime."),
    ],
    "t1-gcf-lcm": [
        Q("What is the GCF of 18 and 30?", "GCF(18, 30) = ?", "6", ["3", "6", "90", "12"],
          "Factors of 18: 1, 2, 3, 6, 9, 18. Factors of 30: 1, 2, 3, 5, 6, 10, 15, 30. The largest shared factor is 6. The GCF can't be larger than the smaller number, which rules out 90 — that's the LCM."),
        Q("What is the LCM of 4 and 6?", "LCM(4, 6) = ?", "12", ["24", "2", "12", "10"],
          "Multiples of 4: 4, 8, 12, … Multiples of 6: 6, 12, … The first one they share is 12. 24 is a common multiple but not the least, and 2 is the GCF."),
        Q("Hot dogs come in packs of 8 and buns in packs of 6. What is the smallest number of each you can buy so they match exactly?",
          "LCM(8, 6) = ?", "24", ["48", "14", "2", "24"],
          "You need a number that is a multiple of both 8 and 6 — their least common multiple. Multiples of 8: 8, 16, 24, and 24 is also 4 × 6. So buy 3 packs of hot dogs and 4 packs of buns."),
    ],
}

TIER2 = {
    "t2-proportional-relationships": [
        Q("4 notebooks cost $10. At the same rate, how much do 10 notebooks cost?", "$10 ÷ 4 = $2.50 each", "$25",
          ["$16", "$25", "$40", "$100"],
          "Each notebook costs $10 ÷ 4 = $2.50, so 10 notebooks cost 10 × $2.50 = $25. In a proportional relationship the price per item never changes."),
        Q("Which equation shows a proportional relationship?", "y = kx", "y = 6x", ["y = 6x", "y = 6x + 2", "y = x + 6", "y = 6"],
          "Proportional means y = kx: y is always the same multiple of x, and the graph passes through (0, 0). Adding a constant (+2 or +6) shifts the line off the origin, so it is no longer proportional."),
        Q("The point (3, 12) lies on the graph of a proportional relationship. What is the constant of proportionality?",
          "k = y ÷ x", "4", ["36", "9", "15", "4"],
          "k = y ÷ x = 12 ÷ 3 = 4, so the equation is y = 4x. Every point on the line has y four times x, including (1, 4) — the constant is the y-value when x is 1."),
    ],
    "t2-solving-one-step-equations": [
        Q("Solve: x − 12 = 5", "x − 12 + 12 = 5 + 12", "x = 17", ["x = 7", f"x = {M}7", "x = 17", "x = 60"],
          "Undo subtracting 12 by adding 12 to both sides: x = 5 + 12 = 17. Check: 17 − 12 = 5 ✓. Doing the same thing to both sides keeps the equation balanced."),
        Q(f"Solve: {M}3x = 21", f"x = 21 ÷ ({M}3)", f"x = {M}7", ["x = 7", f"x = {M}7", "x = 18", f"x = {M}63"],
          f"Divide both sides by {M}3: x = 21 ÷ ({M}3) = {M}7. Check: {M}3 × {M}7 = 21 ✓. A positive divided by a negative is negative."),
        Q(f"Solve: x/2 = {M}9", f"x = {M}9 × 2", f"x = {M}18", ["x = 18", f"x = {M}4.5", f"x = {M}11", f"x = {M}18"],
          f"Undo dividing by 2 by multiplying both sides by 2: x = {M}9 × 2 = {M}18. Check: {M}18 ÷ 2 = {M}9 ✓."),
    ],
    "t2-solving-two-step-equations": [
        Q("Solve: 2x + 5 = 17", "2x = 12", "x = 6", ["x = 11", "x = 6", "x = 8.5", "x = 12"],
          "Undo the addition first: 2x = 17 − 5 = 12. Then undo the multiplication: x = 12 ÷ 2 = 6. Check: 2(6) + 5 = 17 ✓."),
        Q("Solve: x/3 − 4 = 2", "x/3 = 6", "x = 18", ["x = 6", f"x = {M}6", "x = 2", "x = 18"],
          "Add 4 to both sides: x/3 = 6. Multiply both sides by 3: x = 18. Check: 18 ÷ 3 − 4 = 2 ✓. Undo the operations in the reverse of the order they were applied."),
        Q(f"Solve: 7 − 3x = {M}8", f"{M}3x = {M}15", "x = 5", [f"x = {M}5", "x = 3", "x = 5", f"x = {M}1"],
          f"Subtract 7 from both sides: {M}3x = {M}15. Divide by {M}3: x = 5. Check: 7 − 3(5) = 7 − 15 = {M}8 ✓. A negative divided by a negative is positive."),
    ],
    "t2-inequalities": [
        Q("Solve: x − 3 ≤ 4", "x ≤ 4 + 3", "x ≤ 7", ["x ≤ 1", "x ≥ 7", "x ≤ 7", "x < 7"],
          "Add 3 to both sides: x ≤ 7. On a number line, that's a closed dot at 7 shaded to the left — 7 itself is included because of the 'or equal to'."),
        Q(f"Solve: {M}4x > 12", f"divide by {M}4 and flip", f"x < {M}3", [f"x > {M}3", f"x < {M}3", "x > 3", "x < 3"],
          f"Divide both sides by {M}4 and flip the inequality sign: x < {M}3. Dividing by a negative reverses the order of numbers. Check with x = {M}4: {M}4 × {M}4 = 16, and 16 > 12 ✓."),
        Q("Which inequality means 'x is at least 18'?", "18 or more", "x ≥ 18", ["x > 18", "x ≤ 18", "x < 18", "x ≥ 18"],
          "'At least 18' means 18 or more, so 18 itself is allowed: x ≥ 18. 'More than 18' would be x > 18, which leaves 18 out."),
    ],
    "t2-intro-variables": [
        Q("Simplify: 3(x + 4)", "3 · x + 3 · 4", "3x + 12", ["3x + 4", "3x + 12", "x + 12", "7x"],
          "The 3 multiplies everything inside the parentheses: 3 × x + 3 × 4 = 3x + 12. Multiplying only the x (3x + 4) is the common slip — this is the distributive property."),
        Q("Evaluate 5n − 2 when n = 3.", "5(3) − 2 = ?", "13", ["13", "15", "17", "11"],
          "Replace n with 3: 5 × 3 − 2 = 15 − 2 = 13. A variable is a placeholder for a number, and 5n means 5 times n."),
        Q("Which expression means 'a number decreased by 7, then doubled'?", "first − 7, then × 2", "2(n − 7)",
          ["2n − 7", "n − 14", "2(n − 7)", "7 − 2n"],
          "Order matters: first n − 7, then double the result, which needs parentheses: 2(n − 7). 2n − 7 doubles first and subtracts afterward, which gives a different number."),
    ],
    "t2-area-perimeter": [
        Q("A rectangle is 9 cm by 4 cm. What is its area?", "A = l × w", "36 cm²", ["13 cm²", "26 cm²", "36 cm²", "18 cm²"],
          "Area = length × width = 9 × 4 = 36 cm² — the number of 1 cm squares that fit inside. 26 is the perimeter, the distance around the outside."),
        Q("A rectangle has a perimeter of 30 m and a length of 10 m. What is its width?", "30 = 2(10) + 2w", "5 m",
          ["5 m", "20 m", "3 m", "10 m"],
          "Perimeter = 2 × length + 2 × width, so 30 = 20 + 2w, which gives 2w = 10 and w = 5 m. Check: 10 + 5 + 10 + 5 = 30 ✓."),
        Q("A parallelogram has a base of 12 ft and a height of 5 ft. What is its area?", "A = b × h", "60 ft²",
          ["34 ft²", "30 ft²", "17 ft²", "60 ft²"],
          "Area = base × height = 12 × 5 = 60 ft². Cut the slanted triangle off one end and slide it to the other, and you get a 12 by 5 rectangle with the same area."),
    ],
    "t2-coordinate-plane": [
        Q(f"The point (2, {M}6) is in which quadrant?", "x > 0, y < 0", "Quadrant IV",
          ["Quadrant I", "Quadrant II", "Quadrant III", "Quadrant IV"],
          "A positive x means right of the origin and a negative y means below it. Right and down is Quadrant IV. Quadrants are numbered counterclockwise, starting from the upper right."),
        Q(f"What is the distance between ({M}4, 3) and (5, 3)?", f"5 − ({M}4) = ?", "9", ["1", "9", "8", "7"],
          f"Both points have y = 3, so they lie on the same horizontal line, and the distance is the difference in x: 5 − ({M}4) = 9. Count it: 4 units to reach 0, then 5 more."),
        Q("Which point lies on the y-axis?", "x = 0", f"(0, {M}5)", [f"({M}5, 0)", "(5, 5)", f"(0, {M}5)", f"({M}5, {M}5)"],
          f"Every point on the y-axis has x = 0 — you haven't moved left or right. ({M}5, 0) is on the x-axis instead, where y = 0."),
    ],
    "t2-percent-change": [
        Q("A town's population grows from 400 to 500. What is the percent increase?", "(500 − 400) ÷ 400", "25%",
          ["20%", "100%", "25%", "80%"],
          "The change is 500 − 400 = 100. Divide by the ORIGINAL amount: 100 ÷ 400 = 0.25 = 25%. Dividing by the new amount (100 ÷ 500 = 20%) is the most common mistake."),
        Q("A $60 item is marked down 15%. What is the new price?", "$60 × 0.85", "$51", ["$45", "$51", "$9", "$69"],
          "15% of $60 is $9, and $60 − $9 = $51. Or multiply by 0.85, since a 15% decrease leaves 85% of the price."),
        Q("A price rises 10% and then falls 10%. Compared with the original, the final price is:", "1.10 × 0.90 = ?",
          "1% lower", ["1% lower", "The same", "1% higher", "20% lower"],
          "Try $100: up 10% is $110, then down 10% of $110 is $11, leaving $99. The decrease is taken from a bigger number, so the two changes don't cancel — 1.10 × 0.90 = 0.99."),
    ],
    "t2-unit-rates-pricing": [
        Q("Which is the better buy: 5 lb for $8, or 8 lb for $12?", "$ per pound", "8 lb for $12",
          ["8 lb for $12", "5 lb for $8", "They cost the same per pound", "Not enough information"],
          "Compare unit prices: $8 ÷ 5 = $1.60 per pound and $12 ÷ 8 = $1.50 per pound. The 8 lb bag costs less per pound, so it's the better buy — as long as you'll use it all."),
        Q("A cyclist rides 45 miles in 3 hours. At the same rate, how far will she ride in 5 hours?", "45 ÷ 3 × 5", "75 miles",
          ["15 miles", "135 miles", "75 miles", "53 miles"],
          "Unit rate first: 45 ÷ 3 = 15 miles per hour. Then 15 × 5 = 75 miles. Finding the rate for one hour makes any other time easy."),
        Q("A 12-pack of water costs $4.20. What is the price per bottle?", "$4.20 ÷ 12", "$0.35",
          ["$0.42", "$2.86", "$0.53", "$0.35"],
          "Divide the total cost by the number of bottles: $4.20 ÷ 12 = $0.35. Dividing the other way (12 ÷ 4.20 ≈ 2.86) gives bottles per dollar, not dollars per bottle."),
    ],
    "t2-scale-drawings": [
        Q("A map scale is 1 inch = 50 miles. Two cities are 3.5 inches apart on the map. How far apart are they?",
          "3.5 × 50", "175 miles", ["53.5 miles", "175 miles", "150 miles", "14.3 miles"],
          "Each map inch stands for 50 miles, so 3.5 inches is 3.5 × 50 = 175 miles. A map scale is just a unit rate: miles per map inch."),
        Q("A model car is built at a scale of 1:24. The real car is 4.8 m long. How long is the model?", "4.8 ÷ 24",
          "0.2 m", ["0.2 m", "115.2 m", "5 m", "2 m"],
          "1:24 means every model length is 1/24 of the real length: 4.8 ÷ 24 = 0.2 m, which is 20 cm. Multiplying by 24 instead would make the model bigger than the car."),
        Q("A floor plan uses the scale 1 cm = 2 m. A room is 5 cm by 4 cm on the plan. What is the room's real area?",
          "(5 × 2) × (4 × 2)", "80 m²", ["20 m²", "40 m²", "80 m²", "160 m²"],
          "Convert each length first: 5 cm → 10 m and 4 cm → 8 m, so the area is 10 × 8 = 80 m². Scaling the plan's area (20) by 2 gives 40, which is wrong — area scales by the square of the scale factor, 2² = 4."),
    ],
    "t2-simple-interest": [
        Q("What is the simple interest on $1,200 at 5% per year for 3 years?", "I = P × r × t", "$180",
          ["$60", "$180", "$1,380", "$18"],
          "I = P × r × t = $1,200 × 0.05 × 3 = $180. $60 is only one year's interest, and $1,380 is the total including the original $1,200."),
        Q("How many years does it take $800 to earn $96 in simple interest at 4% per year?", "t = I ÷ (P × r)", "3 years",
          ["3 years", "2 years", "4 years", "12 years"],
          "One year's interest is $800 × 0.04 = $32. $96 ÷ $32 = 3 years. Rearranging I = P × r × t gives t = I ÷ (P × r)."),
        Q("You borrow $2,000 at 7% simple interest for 2 years. How much do you repay in total?", "P + P × r × t",
          "$2,280", ["$280", "$2,140", "$2,800", "$2,280"],
          "Interest = $2,000 × 0.07 × 2 = $280. You repay the amount borrowed plus the interest: $2,000 + $280 = $2,280. $2,140 counts only one year of interest."),
    ],
    "t2-absolute-value": [
        Q(f"Evaluate |{M}7| + |3|.", "7 + 3", "10", ["4", "10", f"{M}4", f"{M}10"],
          f"|{M}7| = 7 and |3| = 3, so the sum is 10. Absolute value is distance from 0, and distance is never negative."),
        Q("Solve: |x| = 6", "distance 6 from 0", f"x = 6 or x = {M}6", ["x = 6", f"x = {M}6", f"x = 6 or x = {M}6", "No solution"],
          f"Two numbers are 6 units from 0: 6 and {M}6. Absolute value equations usually have two answers because distance can be measured in either direction."),
        Q(f"How many solutions does |x + 2| = {M}5 have?", "|…| ≥ 0", "None", ["None", "One", "Two", "Infinitely many"],
          f"Absolute value can never be negative, so no value of x makes |x + 2| equal {M}5. Spotting the negative on the right lets you answer before doing any algebra."),
    ],
}

# ── Every numeric answer re-derived independently from the arithmetic ─────────
def fr(x):
    x = F(x)
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"

def mixed(x):
    x = F(x); w, r = divmod(x.numerator, x.denominator)
    return f"{w} {fr(F(r, x.denominator))}" if r else str(w)

def neg(n):
    return f"{M}{abs(n)}" if n < 0 else str(n)

def money(x):
    x = round(float(x), 2)
    return f"${x:,.0f}" if x == int(x) else f"${x:,.2f}"

def ratio(a, b):
    g = math.gcd(a, b); return f"{a // g}:{b // g}"

CHECKS = [
    ("t1-fractions-intro", 0, fr(1 - F(3, 8))),
    ("t1-fractions-intro", 2, fr(3 * F(1, 5))),
    ("t1-equivalent-fractions", 1, str(3 * 20 // 4)),
    ("t1-equivalent-fractions", 2, fr(F(15, 25))),
    ("t1-adding-fractions", 0, fr(F(5, 6) - F(1, 6))),
    ("t1-adding-fractions", 1, fr(F(1, 4) + F(1, 6))),
    ("t1-adding-fractions", 2, fr(F(2, 3) - F(1, 2)) + " cup"),
    ("t1-multiplying-fractions", 0, fr(F(3, 5) * 10)),
    ("t1-multiplying-fractions", 1, fr(F(2, 3) / 4)),
    ("t1-multiplying-fractions", 2, fr(2 / F(1, 3))),
    ("t1-ratios", 0, ratio(12, 18)),
    ("t1-ratios", 1, str(90 // 3)),
    ("t1-ratios", 2, f"{fr(F(2, 6) * 15)} cups"),
    ("t1-percentages", 0, fr(F(25, 100) * 80)),
    ("t1-percentages", 1, f"{fr(F(3, 4) * 100)}%"),
    ("t1-percentages", 2, money(40 * F(70, 100))),
    ("t1-negative-numbers", 0, neg(4 - 9)),
    ("t1-negative-numbers", 1, neg(-6 - (-2))),
    ("t1-negative-numbers", 2, f"{neg(-3 + 8)}°F"),
    ("t1-order-of-operations", 0, fr(18 - F(6, 3))),
    ("t1-order-of-operations", 1, str(3 * (2 + 4) ** 2)),
    ("t1-order-of-operations", 2, str(10 - 2 * 3 + 1)),
    ("t1-ordering-fractions", 0, fr(max(F(5, 8), F(3, 5)))),
    ("t1-ordering-fractions", 1, " > ".join(fr(x) for x in sorted([F(2, 3), F(3, 4), F(1, 2)], reverse=True))),
    ("t1-ordering-fractions", 2, fr(min([F(4, 9), F(1, 5), F(7, 8), F(1, 10)], key=lambda x: abs(x - F(1, 2))))),
    ("t1-mixed-numbers", 0, fr(2 + F(3, 5))),
    ("t1-mixed-numbers", 1, mixed(F(17, 3))),
    ("t1-mixed-numbers", 2, mixed((4 + F(1, 4)) - (1 + F(3, 4)))),
    ("t1-decimals-intro", 0, str(float(F(7, 20)))),
    ("t1-decimals-intro", 1, str(float(F(6, 10) + F(25, 100)))),
    ("t1-decimals-intro", 2, fr(F(4, 10))),
    ("t1-factors-multiples", 0, str([n for n in (27, 63, 47, 17) if n % 7 == 0][0])),
    ("t1-factors-multiples", 1, str(sum(1 for d in range(1, 13) if 12 % d == 0))),
    ("t1-factors-multiples", 2, str([n for n in (21, 13, 19, 23) if any(n % d == 0 for d in range(2, n))][0])),
    ("t1-gcf-lcm", 0, str(math.gcd(18, 30))),
    ("t1-gcf-lcm", 1, str(math.lcm(4, 6))),
    ("t1-gcf-lcm", 2, str(math.lcm(8, 6))),
    ("t2-proportional-relationships", 0, money(F(10, 4) * 10)),
    ("t2-proportional-relationships", 2, fr(F(12, 3))),
    ("t2-solving-one-step-equations", 0, f"x = {neg(5 + 12)}"),
    ("t2-solving-one-step-equations", 1, f"x = {neg(21 // -3)}"),
    ("t2-solving-one-step-equations", 2, f"x = {neg(-9 * 2)}"),
    ("t2-solving-two-step-equations", 0, f"x = {(17 - 5) // 2}"),
    ("t2-solving-two-step-equations", 1, f"x = {(2 + 4) * 3}"),
    ("t2-solving-two-step-equations", 2, f"x = {neg((-8 - 7) // -3)}"),
    ("t2-inequalities", 0, f"x ≤ {4 + 3}"),
    ("t2-inequalities", 1, f"x < {neg(12 // -4)}"),
    ("t2-intro-variables", 1, str(5 * 3 - 2)),
    ("t2-area-perimeter", 0, f"{9 * 4} cm²"),
    ("t2-area-perimeter", 1, f"{(30 - 2 * 10) // 2} m"),
    ("t2-area-perimeter", 2, f"{12 * 5} ft²"),
    ("t2-coordinate-plane", 1, str(5 - (-4))),
    ("t2-percent-change", 0, f"{fr(F(500 - 400, 400) * 100)}%"),
    ("t2-percent-change", 1, money(60 * F(85, 100))),
    ("t2-percent-change", 2, f"{fr((1 - F(110, 100) * F(90, 100)) * 100)}% lower"),
    ("t2-unit-rates-pricing", 0, "8 lb for $12" if F(12, 8) < F(8, 5) else "5 lb for $8"),
    ("t2-unit-rates-pricing", 1, f"{45 // 3 * 5} miles"),
    ("t2-unit-rates-pricing", 2, money(F(420, 100) / 12)),
    ("t2-scale-drawings", 0, f"{fr(F(35, 10) * 50)} miles"),
    ("t2-scale-drawings", 1, f"{float(F(48, 10) / 24)} m"),
    ("t2-scale-drawings", 2, f"{(5 * 2) * (4 * 2)} m²"),
    ("t2-simple-interest", 0, money(1200 * F(5, 100) * 3)),
    ("t2-simple-interest", 1, f"{fr(96 / (800 * F(4, 100)))} years"),
    ("t2-simple-interest", 2, money(2000 + 2000 * F(7, 100) * 2)),
    ("t2-absolute-value", 0, str(abs(-7) + abs(3))),
]

if __name__ == "__main__":
    ok1 = verify(TIER1, [c for c in CHECKS if c[0].startswith("t1-")])
    ok2 = verify(TIER2, [c for c in CHECKS if c[0].startswith("t2-")])
    if not (ok1 and ok2):
        sys.exit(1)
    if "--verify" not in sys.argv:
        inject("data/tier1.ts", TIER1)
        inject("data/tier2.ts", TIER2)
