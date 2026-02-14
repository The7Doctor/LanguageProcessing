import re
import numpy as np

def vectorize_names_Russian(names):
    """
    Compute a heuristic Russian-likeness weight per name.
    Simplified: no conflicting rules, consistent weights.
    Strong Russian boosts dominate over weak nationality penalties.
    """
    weights = []
    for name in names:
        name_lower = name.lower()
        weight = 0

        # Russian signals (strong boost)
        if re.search(r'(ov|ev|in|ova|ina|sky|ski)$', name_lower):
            weight += 5
        if re.search(r'(ovich|evich|ovna|evna)$', name_lower):
            weight += 5
        if name_lower.endswith('kov'):
            weight += 5
        if name_lower.endswith('nko'):
            weight += 4
        
        # Cyrillic (very strong Russian signal)
        if re.search(r'[жшщыэюяёЖШЩЫЭЮЯЁ]', name):
            weight += 15

        # Weak nationality-specific penalties (won't outweigh Russian)
        if re.search(r'[ñáéíóúüÑÁÉÍÓÚÜ]', name_lower):
            weight -= 1
        if 'rqu' in name_lower or 'rq' in name_lower:
            weight -= 1

        if re.search(r'^(mac|mc)', name_lower):
            weight -= 1
        if 'cd' in name_lower and not name_lower.endswith('ov'):
            weight -= 1

        if len(name_lower) <= 4 and name_lower not in ['ivan', 'yana', 'ivan', 'ivan']:
            weight -= 1
        if name_lower.endswith('yun') or name_lower.startswith('shin'):
            weight -= 1

        if re.search(r'[ßäöüÄÖÜ]', name_lower):
            weight -= 1
        if name_lower.endswith('nz') or name_lower.endswith('enz'):
            weight -= 1

        if 'eau' in name_lower or name_lower.endswith('eur'):
            weight -= 1

        if name_lower.startswith('tak') or name_lower.startswith('yama'):
            weight -= 1

        if name_lower.startswith('jin') or name_lower.endswith('eng'):
            weight -= 1

        if name_lower.endswith('los') or name_lower.endswith('ulos'):
            weight -= 1

        if name_lower.startswith("o'") and 'ov' not in name_lower:
            weight -= 1

        if name_lower.startswith('bell') or name_lower.endswith('ci'):
            weight -= 1

        if name_lower.startswith('gan'):
            weight -= 1

        if name_lower.endswith('ton') or name_lower.endswith('ett'):
            weight -= 1
        if 'ing' in name_lower:
            weight -= 1

        if 'sz' in name_lower or re.search(r'(ski|ska)$', name_lower):
            weight -= 1

        if name_lower.endswith('eir'):
            weight -= 1

        if name_lower.endswith('lik') or 'cer' in name_lower[:3]:
            weight -= 1

        if name_lower.endswith('kim') or name_lower.startswith('mach'):
            weight -= 1

        weights.append(int(weight))
    return weights

# Load data
names, nations = np.loadtxt('surnames-dev.csv', delimiter=',', usecols=(0,1), dtype=str).T
weights = vectorize_names_Russian(names)

# Find Russian names with low scores (< 1)
russian_mask = nations == 'Russian'
russian_names = names[russian_mask]
russian_weights = np.array(weights)[russian_mask]

low_scoring = russian_names[russian_weights < 1]
low_weights = russian_weights[russian_weights < 1]

print(f"Russian names with weight < 1:")
print(f"Total low-scoring: {len(low_scoring)}")
print(f"\nExamples:")
for name, weight in sorted(zip(low_scoring, low_weights))[:30]:
    print(f"  {name:<20} weight={weight:>2}")
