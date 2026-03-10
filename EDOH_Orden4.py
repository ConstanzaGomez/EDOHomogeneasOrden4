import sympy as sp

# Definir orden de la ecuacion diferencial
def orden(orden):
    if orden == 4:
        print("La ecuacion diferencial es de cuarto orden.")
    elif orden == 3:
        print("La ecuacion diferencial es de tercer orden.")
    elif orden == 2:
        print("La ecuacion diferencial es de segundo orden.")
    elif orden == 1:
        print("La ecuacion diferencial es de primer orden.")
    else: 
        print("Orden no valido. Por favor ingrese un numero entre 1 y 4.")
    return orden

# Definir ecuacuion diferencial (por teclado)
def ecuacion_diferencial(x, y, orden):
    #Defino que y es una funcion de x, y defino las derivadas
    x= sp.symbols('x')
    y= sp.Function('y')(x)
    der1= y.diff(x);der2= y.diff(x, 2);der3= y.diff(x, 3) ;der4= y.diff(x, 4)
    if orden == 4:
        ecuacion = sp.Eq(int(input("Ingrese el coeficiente de la cuarta derivada: "))*der4 + int(input("Ingrese el coeficiente de la tercera derivada: "))*der3 + int(input("Ingrese el coeficiente de la segunda derivada: "))*der2 + int(input("Ingrese el coeficiente de la primera derivada: "))*der1 + int(input("Ingrese el coeficiente de y: "))*y, 0)
    elif orden == 3:
        ecuacion = sp.Eq(int(input("Ingrese el coeficiente de la tercera derivada: "))*der3 + int(input("Ingrese el coeficiente de la segunda derivada: "))*der2 + int(input("Ingrese el coeficiente de la primera derivada: "))*der1 + int(input("Ingrese el coeficiente de y: "))*y, 0)
    elif orden == 2:
        ecuacion = sp.Eq(int(input("Ingrese el coeficiente de la segunda derivada: "))*der2 + int(input("Ingrese el coeficiente de la primera derivada: "))*der1 + int(input("Ingrese el coeficiente de y: "))*y, 0)
    elif orden == 1:
        ecuacion = sp.Eq(int(input("Ingrese el coeficiente de la primera derivada: "))*der1 + int(input("Ingrese el coeficiente de y: "))*y, 0)
    # Mejorar visualizacion de la ecuacion diferencial
    visual_y = sp.Symbol("y")
    visual_y1 = sp.Symbol("y'")
    visual_y2 = sp.Symbol("y''")
    visual_y3 = sp.Symbol("y'''")
    visual_y4 = sp.Symbol("y^{(4)}")
    ecuacion_visual= ecuacion.subs({der4: visual_y4, der3: visual_y3, der2: visual_y2, der1: visual_y1, y: visual_y})
    print("La ecuacion diferencial es: ", ecuacion_visual)
    return ecuacion

# Definir polinomio caracteristico (m)
def polinomio_caracteristico(ecuacion, orden):
    x = sp.symbols('x')
    y = sp.Function('y')(x)
    m= sp.symbols('m')
    der1= y.diff(x);der2= y.diff(x, 2);der3= y.diff(x, 3);der4= y.diff(x, 4)
    lado_izq= ecuacion.lhs
    if orden == 4:
        polinomio = lado_izq.subs({der4: m**4, der3: m**3, der2: m**2, der1: m, y: 1})
    elif orden == 3:
        polinomio = lado_izq.subs({der3: m**3, der2: m**2, der1: m, y: 1})
    elif orden == 2:
        polinomio = lado_izq.subs({der2: m**2, der1: m, y: 1})
    elif orden == 1:
        polinomio = lado_izq.subs({der1: m, y: 1})
    # Mejorar visualizacion del polinomio caracteristico
    visual_m = sp.Symbol("m");visual_m1 = sp.Symbol("m^1"); visual_m2 = sp.Symbol("m^2"); visual_m3 = sp.Symbol("m^3"); visual_m4 = sp.Symbol("m^4")
    polinomio_visual= polinomio.subs({m: visual_m, m**1: visual_m1, m**2: visual_m2, m**3: visual_m3, m**4: visual_m4})
    print("El polinomio caracteristico es: ", polinomio_visual)
    return polinomio

# Calcular las raices del polinomio caracteristico
def raices_polinomio(polinomio):
    m = sp.symbols('m')
    raices= sp.roots(polinomio, m)
    print("Las raices del polinomio caracteristico son: ", raices)
    return raices

# Armar ecuacion diferencial homogenea a partir de las raices
def ecuacion_diferencial_homogenea(raices_dict):
    x= sp.symbols('x')
    solucion_general = 0
    contador_constantes=1
    for raiz, multiplicidad in raices_dict.items():
        # Raiz real
        if sp.im(raiz) == 0:
            for i in range(multiplicidad):
                solucion_general += sp.symbols(f'C{contador_constantes}') * x**i * sp.exp(raiz * x)
                contador_constantes += 1
        # Raiz compleja
        elif sp.im(raiz) != 0:
            for i in range(multiplicidad):
                alfa= sp.re(raiz) # Parte real de la raiz
                beta= sp.im(raiz) # Parte imaginaria de la raiz
                termino= x**i * sp.exp(alfa * x) * (sp.symbols(f'C{contador_constantes}') * sp.cos(beta * x) + sp.symbols(f'D{contador_constantes}') * sp.sin(beta * x))
                solucion_general += termino
                contador_constantes += 2
    print("La solucion general es: ", solucion_general)
    return solucion_general

# Main

orden_ec = int(input("Ingrese el orden de la ecuacion diferencial: "))
ec=ecuacion_diferencial(sp.symbols('x'), sp.Function('y')(sp.symbols('x')), orden(orden_ec))
pol=polinomio_caracteristico(ec, orden_ec)
raiz=raices_polinomio(pol)
sol=ecuacion_diferencial_homogenea(raiz)




