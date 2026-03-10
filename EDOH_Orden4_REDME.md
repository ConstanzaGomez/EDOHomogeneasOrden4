https://docs.sympy.org/latest/guides/solving/find-roots-polynomial.html

#Calcular las raices del polinomio caracteristico
def raices_polinomio(polinomio):
    m = sp.symbols('m')
    raices= sp.roots(polinomio, m)
    print("Las raices del polinomio caracteristico son: ", raices)
    return raices

se uso la funcion .root() en lugar de .solve() de sympy ya que .solve() no admite la multiplicidad de raices,
pero .root() tiene una contra ya que Calcula las raíces simbólicas de un polinomio univariado; fallará para la mayoría de los polinomios de alto grado (cinco o más). Como el maximo orden que trabajo en el polinomio es 4, se puede usar .root(). 

Si se quiere trabajar con funciones de orden mayores que 4 se puede usar .all_roots() ya que puede encontrar todas las raíces exactamente de un polinomio de grado arbitrariamente grande. 

#Planteo del problema
1.Pedir orden de la ED, que el programa distinga cada orden if
2.Pedir EDH por teclado que la arme de acuerdo a su orden y la mueste con su orden
3.Obtener polinomio característico (m) de la ecuacion ingresada, quedarme con el lado izquierdo porque se iguala a 0 y mostrar polinomio
4.Obtener Raíces del polinomio (función de Python (.roots))  
5.Armar Y_h: 
    -if de acuerdo a raíces 
    -Constantes C 
    -(Multiplicar por X^n en caso de raíces repetidas)
#-----------------------------------------------------------------------------
Correr test: 
    pytest .\test.py
Correr programa sin test: 
    python C:\Users\Coni\PyCharmProjects\pythonProject\project\EDOH_Orden4.py
