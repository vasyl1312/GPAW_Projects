from ase import Atoms
from gpaw import GPAW

# 1. Створюємо атом водню в центрі куба 6x6x6
h = Atoms('H', positions=[[3, 3, 3]], cell=[6, 6, 6], pbc=False)

# 2. Підключаємо калькулятор GPAW (найпростіші налаштування)
# mode='lcao' швидше для тесту, ніж сітка
calc = GPAW(mode='lcao', xc='LDA', txt=None) 
h.calc = calc

# 3. Рахуємо енергію
energy = h.get_potential_energy()

print(f"Успіх! Розрахунок пройшов.")
print(f"Енергія атома водню: {energy:.3f} eV")