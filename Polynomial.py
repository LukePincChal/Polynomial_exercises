
import numpy as np
import keyboard as kb
from random import randint

class poly:
  def __init__(self, degree=2, difficulty=1):
    self.degree = degree
    self.difficulty = difficulty

  def product(self):

    total = [1, randint(-self.difficulty*3, self.difficulty*3)]
    roots = [total[1]]
    for i in range(self.degree-1):

      b = [1, randint(-self.difficulty*3, self.difficulty*3)]

      total = self._poly_mul(total, b)



      roots.append(b[1])

      
    self.roots = roots
    return self._equation(total)

  def _poly_mul(self, p1, p2):
    poly = np.zeros((len(p1)+len(p2)-1))
    for i in range(len(p1)):
        for j in range(len(p2)):
            poly[i+j] += p1[i]*p2[j]
    return poly

  def _equation(self, item):
    equation = f""
    for pos, i in enumerate(item):
      equation+= f"{ round(i)}x^{len(item)-1-pos} +"
    return equation[:-4]

  def roots(self): 
    return self.roots

Times = int(input("Choose how many times would you like to train? >>"))
N = int(input("Choose the degree the equation will be: >>"))
Level = int(input("\nChoose how hard(diverse) the root(s) will be: >>"))

while Times>0:
  activity = poly(N, Level)
  print("\n", activity.product())
  print(f"\nTo know what is the answer, press space")
  
  kb.wait("space")
  print(activity.roots)
  Times-= 1
