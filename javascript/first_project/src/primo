let lastValue = 0; 

export function obtenerMultiplicador(valor) {

	if (Number.isNaN(valor)) {
		valor = 1;
	}
	if (valor < 1) {
		valor = 1;
	}
	if (valor != lastValue) {
		primo.value = calcularPrimo(valor);
		lastValue = valor;
	}
	if (valor > 10) {
		valor = 10;
	}
	multiplicador.value = valor;
	return (valor);
}

export function esPrimo(valor) {
    if (valor < 2) return false;
    for (let i = 2; i * i <= valor; i++) {
        if (valor % i === 0) return false;
    }
    return true;
}

export function calcularPrimo(valor) {
    if (valor < 2) valor = 2;
    while (!esPrimo(valor)) valor++;
    return valor;
}

export function enesimoPrimo(n) {
    if (n < 1) return null;
    let candidato = 2, encontrados = 0;
    while (true) {
        if (esPrimo(candidato)) {
            encontrados++;
            if (encontrados === n) return candidato;
        }
        candidato++;
    }
}

export function resetearPrimo() {
    lastValue = 0;
    multiplicador.value = 1;
    primo.value = calcularPrimo(1); // o 0, como prefieras
}
