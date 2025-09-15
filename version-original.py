# Esta version usa una version antigua de mediapipe (≤0.8.x)

import cv2
import mediapipe as mp
import serial

# Configuracion de puerto serial
#com = serial.Serial("COMXXX", 9600, write_timeout=10) # Enviar data cada 10ms (En el codigo de arduino de la misma manera se debe de configurar el tiemout)

d = 'd'
i = 'i'
p = 'p'

# Declarar detector
detector = mp.solutions.face_detection
dibujo = mp.solutions.drawing_utils

# Video Capture
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Ciclo de trabajo

with detector.FaceDetection(min_detection_confidence=0.75) as rostros:
    while True:
        ret, frame = cap.read()

        # Aplicar espejos en los frames para que nos vea conforme nosotros nos movemos.
        frame = cv2.flip(frame, 1)

        # Correcion de color
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detectar rostros
        resultado = rostros.process(rgb)

        # Verificar si hay rostros,
        if resultado.detections is not None:
            for rostro in resultado.detections:
                dibujo.draw_detection(frame, rostro, dibujo.DrawingSpec(color=(0,255,0),))

                for id, puntos in enumerate(resultado.detections):

                    # Mostrar toda la informacion
                    print("Puntos: ", resultado.detections)

                    # Extrar el ancho y el alto del frame
                    al, an, c = frame.shape

                    # Extraer el centro de la pantalla
                    centro = int( an / 2 )

                    # Extraer las coordenadas x e y min
                    x = puntos.locations_data.relative_bouding_box.xmin
                    y = puntos.locations_data.relative_bouding_box.ymin

                    # Extraer ancho y alto
                    ancho = puntos.locations_data.relative_bouding_box.width
                    alto = puntos.locations_data.relative_bouding_box.height

                    # Pasar X e Y a coordenadas en pixeles
                    x, y = int(x * an), int(y * al)
                    print("X, Y: ", x, y)

                    # Pasar ancho y alto a pixeles
                    x1, y1 = int(ancho * an), int(alto * al)

                    # Extraer punto central
                    cx = (x + (x + x1)) // 2 # Division entera
                    cy = (y + (y + y1)) // 2 # Division entera
                    #print("Centro: ", cx, cy)

                    # Mostrar el punto en el centro
                    cv2.circle(frame, (cx, cy), 3,(0,0,255), cv2.FILLED)
                    cv2.line(frame, (cx,0), (cx, 480), (0,0,255),2)

                    # Condiciones para mover el servo
                    if cx < centro - 50: # El 50 es un margen dado a que el pixel nunca estará en el centro.
                        # Mover hacia la derecha
                        print("Moviendo a la izquierda")
                        #com.write(i.encode('ascii'))
                    elif cx > centro + 50:
                        # Mover hacia la derecha
                        print("Moviendo a la derecha")
                        #com.write(d.encode('ascii'))
                    elif cx == centro:
                        # Detener el servo
                        print("Deteniendo el servo")
                        #com.write(p.encode('ascii'))

        cv2.imshow("Camara", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

cap.release()
cv2.destroyAllWindows()