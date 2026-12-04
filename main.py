# One-pan omelette recipe, exact amounts and timed steps.
import os

ENTRY = """Brown-butter leek, Gruyere and sage omelette (serves 1, 20cm pan, 18 min)
Ingredients: 3 eggs (150g), 30ml milk, 3g salt, 1g pepper; 15g butter, 80g leek sliced 3mm, 1g sugar, 40g grated Gruyere, 6 sage leaves, 5g lemon zest, 5g chives.
1. Whisk eggs, milk, salt, pepper 30 seconds; rest 5 minutes.
2. Medium-low heat (140C): melt 10g butter, cook leek and sugar 6 minutes, stirring each minute, until soft and sweet. Tip onto a plate.
3. Low heat (90C): melt 5g butter with sage 30 seconds until foaming and nutty; lift sage out.
4. Pour in eggs. Stir small circles 20 seconds, shake pan level, leave 30 seconds until edges set and centre still glossy.
5. Scatter leek and Gruyere over one half, fold over, slide onto a warm plate, rest 60 seconds. Top with sage, lemon zest, chives.
Variations: swap leek for 60g spinach wilted 1 minute plus 30g feta; or add 40g diced ham with the leek in step 2.
Fluffy, never rubbery: low heat, pull it glossy, let the 60-second rest finish the centre."""

assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
