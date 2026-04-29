import math
import time
import os

def rotating_infinity_xl():
    # Aumente os valores de width e height se o seu terminal for grande
    width = 190 
    height = 50
    chars = ".,-~:;=!*#$@"
    
    A, B = 0, 0
    
    # Limpa a tela e esconde o cursor (em alguns terminais)
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\033[?25l", end="") 

    try:
        while True:
            output = [' '] * (width * height)
            zbuffer = [0] * (width * height)
            
            # t percorre a curva, phi percorre a espessura do tubo
            t = 0
            while t < 2 * math.pi:
                t += 0.05 # Passo menor para não deixar buracos na forma maior
                phi = 0
                while phi < 2 * math.pi:
                    phi += 0.1
                    
                    # Lemniscata de Bernoulli (ajustada para ser mais larga)
                    # O multiplicador 3.0 controla a escala base da curva
                    scale = 3.0
                    dist = scale / (3 - math.cos(2 * t))
                    circle_x = dist * math.cos(t)
                    circle_y = dist * math.sin(2 * t) / 2
                    
                    cos_t, sin_t = math.cos(t), math.sin(t)
                    cos_phi, sin_phi = math.cos(phi), math.sin(phi)
                    
                    # Coordenadas 3D (aumentamos a espessura do tubo para 0.2)
                    x = circle_x + 0.2 * cos_phi
                    y = circle_y + 0.2 * sin_phi
                    z = 0.2 * math.sin(phi + t)
                    
                    # Rotações nos eixos
                    # Rotação X
                    y_rot = y * math.cos(A) - z * math.sin(A)
                    z_rot = y * math.sin(A) + z * math.cos(A)
                    # Rotação Z
                    x_final = x * math.cos(B) - y_rot * math.sin(B)
                    y_final = x * math.sin(B) + y_rot * math.cos(B)
                    z_final = z_rot + 10 # Distância da câmera
                    
                    ooz = 1 / z_final # One over Z
                    
                    # Projeção XL (valores aumentados para 80 e 40)
                    xp = int(width / 2 + 80 * ooz * x_final)
                    yp = int(height / 2 + 40 * ooz * y_final)
                    
                    # Cálculo de Luminosidade
                    L = cos_phi * cos_t * math.sin(B) - math.cos(A) * cos_phi * sin_t - \
                        math.sin(A) * sin_phi + 0.2 * math.cos(B) * (cos_phi * sin_t - math.sin(A) * cos_phi * cos_t)
                    
                    if 0 <= xp < width and 0 <= yp < height:
                        idx = xp + yp * width
                        if ooz > zbuffer[idx]:
                            zbuffer[idx] = ooz
                            luminance_index = int(L * 8)
                            output[idx] = chars[max(0, min(len(chars)-1, luminance_index))]
            
            # Renderização
            print("\033[H", end="")
            frame = ""
            for i in range(len(output)):
                frame += output[i]
                if (i + 1) % width == 0:
                    frame += "\n"
            print(frame, end="")
            
            A += 0.07
            B += 0.03
            time.sleep(0.01)

    except KeyboardInterrupt:
        print("\033[?25h\nSaindo...") # Mostra o cursor de volta

if __name__ == "__main__":
    rotating_infinity_xl()