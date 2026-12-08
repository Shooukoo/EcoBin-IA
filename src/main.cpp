#include <Arduino.h>

const int LED_RECICLABLE = 26;     // verde
const int LED_NO_RECICLABLE = 25;  // rojo

void apagarLeds() {
    digitalWrite(LED_RECICLABLE, LOW);
    digitalWrite(LED_NO_RECICLABLE, LOW);
}

void ejecutarComando(char comando) {
    apagarLeds();

    switch (comando) {
        case 'R':
            digitalWrite(LED_RECICLABLE, HIGH);
            Serial.println("Reciclable: LED verde encendido");
            break;

        case 'N':
            digitalWrite(LED_NO_RECICLABLE, HIGH);
            Serial.println("No reciclable: LED rojo encendido");
            break;

        case 'I':
            apagarLeds();
            Serial.println("Incierto: ambos LEDs apagados");
            break;

        case 'X':
            apagarLeds();
            Serial.println("Sistema reiniciado: ambos LEDs apagados");
            break;
    }
}

void setup() {
    pinMode(LED_RECICLABLE, OUTPUT);
    pinMode(LED_NO_RECICLABLE, OUTPUT);

    apagarLeds();
    Serial.begin(115200);
    Serial.println("EcoBin IA listo. Esperando comandos R, N, I o X.");
}

void loop() {
    while (Serial.available() > 0) {
        char comando = Serial.read();

        if (comando == 'R' || comando == 'N' || comando == 'I' || comando == 'X') {
            ejecutarComando(comando);
        }
    }
}
