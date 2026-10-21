import { calcularPrimo, obtenerMultiplicador, resetearPrimo } from './primo.js';
import { mostrarContadores, limpiarMensajes } from './ui.js';

let contador = 0;
let contador2 = 0;
let contador3 = 0;
const temporizador = [];

mostrarContadores(0, 0, 0);
limpiarMensajes();

boton.addEventListener("click", function () {
	const incremento = obtenerMultiplicador(Number(multiplicador.value));

	contador += incremento;
	contador3 += 1;
	count.textContent = "Contador de clicks = " + contador;
	mensaje3.textContent = "Contador real de clicks = " + contador3;

	if (mensaje.textContent === "") {
		mensaje.textContent = "¡El JavaScript funciona!";
		mensaje2.textContent = "";
	} else {
		mensaje.textContent = "";
		mensaje2.textContent = "¿Creando scripts en JS?";
	}
	console.log(lastValue + "lastValue");
});

boton2.addEventListener("click", function () {
	const incremento = obtenerMultiplicador(Number(multiplicador.value));

	boton.disabled = true;
	boton2.disabled = true;
	mensaje2.textContent = "";
	contador2 += incremento;
	contador3 += 1;
	count2.textContent = "Contador de clicks = " + contador2;
	mensaje3.textContent = "Contador real de clicks = " + contador3;
	for (let i = 3; i >= 0; i--) {
		temporizador[i] = setTimeout(function () {
			mensaje2.textContent = i;
		}, (3 - i) * 500);
	}
	temporizador[4] = setTimeout(function () {
		mensaje2.textContent = "¿Creando scripts en JS?";
		boton.disabled = false;
		boton2.disabled = false;
	}, 2000);
});

reset.addEventListener("click", function () {
	for (let i = 0; i <= 4; i++) {
		clearTimeout(temporizador[i]);
	};
	boton.disabled = false;
	boton2.disabled = false;
	contador = 0;
	contador2 = 0;
	contador3 = 0;
	resetearPrimo();
	mensaje.textContent = "";
	mensaje2.textContent = "";
	count.textContent = "Contador de clicks = 0";
	count2.textContent = "Contador de clicks = 0";
	mensaje3.textContent = "Contador real de clicks = 0";
});
