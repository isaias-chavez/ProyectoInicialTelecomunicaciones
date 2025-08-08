// Código Arduino para usar el sensor ultrasónico HC-SR04
// Arnulfo Isaías Chávez Yax — 0900-21-6455

#define TRIG_PIN 9    // Pin de disparo
#define ECHO_PIN 10   // Pin de eco

void setup() {
  Serial.begin(9600);           // Inicia comunicación serial a 9600 bps
  pinMode(TRIG_PIN, OUTPUT);    // TRIG como salida
  pinMode(ECHO_PIN, INPUT);     // ECHO como entrada
}

void loop() {
  // Limpia TRIG
  digitalWrite(TRIG_PIN, LOW);
  delayMicroseconds(2);

  // Envía pulso de 10 µs
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  // Lee duración del pulso en ECHO (µs)
  long duration = pulseIn(ECHO_PIN, HIGH);

  // Calcula distancia en centímetros
  float distanceCm = (duration * 0.0343) / 2.0;

  // Envía dato en formato JSON por serie
  Serial.print("{\"distancia_cm\": ");
  Serial.print(distanceCm, 2);  // 2 decimales
  Serial.println(" }");

  delay(4000);  // Espera 4 segundo antes de la siguiente lectura
}
