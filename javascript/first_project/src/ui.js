export const boton = document.getElementById("boton");
export const boton2 = document.getElementById("boton2");
export const mensaje = document.getElementById("mensaje");
export const mensaje2 = document.getElementById("mensaje2");
export const mensaje3 = document.getElementById("mensaje3");
export const count = document.getElementById("count");
export const count2 = document.getElementById("count2");
export const reset = document.getElementById("reset");
export const multiplicador = document.getElementById("multiplicador");
export const primo = document.getElementById("primo");

export function mostrarContadores(contador, contador2, contador3) {
    count.textContent = "Contador de clicks = " + contador;
    count2.textContent = "Contador de clicks = " + contador2;
    mensaje3.textContent = "Contador real de clicks = " + contador3;
}

export function limpiarMensajes() {
    mensaje.textContent = "";
    mensaje2.textContent = "";
}
