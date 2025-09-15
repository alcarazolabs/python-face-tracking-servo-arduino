import time
import cv2
import mediapipe as mp # Codigo de mediapipe usado compatible con versiones MediaPipe >= 0.10.x
import serial
import time

# Configuracion de puerto serial
com = serial.Serial("COM12", 9600, write_timeout=10) # Enviar data cada 10ms (En el codigo de arduino de la misma manera se debe de configurar el tiemout)

d = 'd' # Comando para indicar mover le servo a la derecha
i = 'i' # Comando para indicar mover le servo a la izquierda
p = 'p' # Comando para indicar 'parar' el servo.

# Declarar detector de rostros
detector = mp.solutions.face_detection
dibujo = mp.solutions.drawing_utils

# Video Capture
cap = cv2.VideoCapture(1, cv2.CAP_DSHOW) # CAP_DSHOW = mejor compatibilidad en Windows


# Ciclo de trabajo

with detector.FaceDetection(min_detection_confidence=0.75) as rostros:
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Aplicar espejo al frame para que la imagen sea como un espejo real
        frame = cv2.flip(frame, 1)

        # Corrección de color: OpenCV usa BGR, Mediapipe necesita RGB
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detectar rostros
        resultado = rostros.process(rgb)

        # Verificar si hay rostros detectados
        if resultado.detections:
            for rostro in resultado.detections:
                # Dibujar el rectángulo y puntos clave del rostro
                dibujo.draw_detection(frame, rostro, dibujo.DrawingSpec(color=(0, 255, 0)))

                # Extraer la caja delimitadora (bounding box)
                bbox = rostro.location_data.relative_bounding_box

                # Obtener dimensiones del frame
                al, an, c = frame.shape

                # Calcular coordenadas en píxeles
                x = int(bbox.xmin * an)
                y = int(bbox.ymin * al)
                w = int(bbox.width * an)
                h = int(bbox.height * al)

                # Calcular el centro de la caja
                cx = x + w // 2
                cy = y + h // 2

                # Dibujar el punto central del rostro
                cv2.circle(frame, (cx, cy), 3, (0, 0, 255), cv2.FILLED)
                cv2.line(frame, (cx, 0), (cx, al), (0, 0, 255), 2)

                # Calcular el centro de la pantalla (en X)
                centro = an // 2

                # ==============================
                # Condiciones para mover el servo
                # ==============================
                if cx < centro - 50:  # margen de 50 píxeles
                    print("Moviendo a la izquierda")
                    com.write(i.encode('ascii'))
                    time.sleep(0.05) # Delay 50ms
                elif cx > centro + 50:
                    print("Moviendo a la derecha")
                    com.write(d.encode('ascii'))
                    time.sleep(0.05)
                else:
                    print("Deteniendo el servo")
                    com.write(p.encode('ascii'))
                    time.sleep(0.05)

        # Mostrar ventana con la cámara
        cv2.imshow("Camara", frame)

        # Salir con tecla ESC
        if cv2.waitKey(1) & 0xFF == 27:
            break

# Liberar recursos
cap.release()
cv2.destroyAllWindows()