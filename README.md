Este repositorio contiene la implementación de un **sistema de monitoreo ambiental** basado en:
- Un **sensor ultrasónico HC-SR04** conectado a un **Arduino Uno**.
- Un **backend en Python/Flask** que lee los datos por puerto serie, almacena un historial y expone una API segura sobre IPv6.
- Una **interfaz web** en HTML/CSS/JavaScript que muestra en tiempo real las lecturas, con scroll automático y botón para reiniciar el cálculo.

El objetivo es transmitir los datos desde el Arduino, a través de una red IPv6, hasta una aplicación web accesible desde cualquier dispositivo IPv6.
