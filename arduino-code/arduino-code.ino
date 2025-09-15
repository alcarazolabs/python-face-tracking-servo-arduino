#include <SoftwareSerial.h>
#include <Servo.h>

// Definir servo
Servo servo;
const int servo_pin = 5;
// Variable para recibir el dato por comunicacion serial:
char dato;

// Variable para setear angulo inicial en el centro el servo
int angulo = 90;

void setup() {
  Serial.begin(9600);
  Serial.setTimeout(10); // Timeout tambien se definio en python.

  servo.attach(servo_pin);
  servo.write(angulo);
  
}

void loop() {
  while(Serial.available()){
    // Obtener dato
    dato = Serial.read();
    delay(10);
    // Mostrar en monitor serial el dato
    Serial.println(dato);

    switch(dato){
      case 'd':
      // Girar el servo a la derecha
      angulo = angulo + 2;
      servo.write(angulo);
      break;

      case 'i':
      // Girar el servo a la izquierda
      angulo = angulo - 2;
      servo.write(angulo);
      break;
      
      case 'p':
      // Parar el servo
      angulo = angulo;
      servo.write(angulo);
      break; 
      
    }

    
  }
}
