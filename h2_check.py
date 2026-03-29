import numpy as np
from ase import Atoms
from gpaw import GPAW, PW

# 1. Створюємо молекулу H2 (два атоми водню)
# Відстань між атомами 0.74 Ангстрема
h2 = Atoms('H2', positions=[(0, 0, 0), (0, 0, 0.74)])

# 2. Додаємо вакуум навколо молекули (щоб вона не "бачила" саму себе)
h2.center(vacuum=2.5)

# 3. Налаштовуємо калькулятор
# mode=PW(300) — це режим плоских хвиль (Plane Waves), cut-off 300 eV
# txt='h2.txt' — результати запишуться у файл h2.txt, а не в терміналі
h2.calc = GPAW(xc='PBE',
               mode=PW(300),
               txt='h2.txt')

# 4. Запускаємо розрахунок енергії
print("Починаю розрахунок...")
energy = h2.get_potential_energy()
print(f'Energy: {energy:.3f} eV')

# 5. Рахуємо сили (forces), що діють на атоми
forces = h2.get_forces()
print(f'Force on atom 2: {forces[0, 2]:.3f} eV/A')