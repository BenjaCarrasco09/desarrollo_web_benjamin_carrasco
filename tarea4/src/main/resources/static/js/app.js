async function evaluarAviso(avisoId) {
    const notaInput = prompt('Ingrese una nota entre 1 y 7 para este aviso:');
    
    if (notaInput === null) return; 
    
    //validar que sea un número entero
    const notaNum = parseInt(notaInput);
    
    //verificar si el input original tenía decimales
    const tieneDecimales = notaInput.includes('.') || notaInput.includes(',');
    
    //Validaciones
    if (isNaN(notaNum)) {
        alert('Error: Debe ingresar un número válido');
        return;
    }
    
    if (tieneDecimales) {
        alert('Error: La nota debe ser un número ENTERO entre 1 y 7 (sin decimales)');
        return;
    }
    
    if (notaNum < 1 || notaNum > 7) {
        alert('Error: La nota debe ser un número entero entre 1 y 7');
        return;
    }
    
    //Verificar que no hayan espacios o caracteres especiales
    if (notaNum.toString() !== notaInput.trim()) {
        alert('Error: La nota debe ser un número ENTERO entre 1 y 7 (sin decimales, espacios o caracteres especiales)');
        return;
    }
    
    try {
        const response = await fetch(`/avisos/${avisoId}/evaluar?nota=${notaNum}`, {
            method: 'POST'
        });
        
        const nuevaNota = await response.text();
        
        // Actualizar la nota en la tabla
        document.getElementById(`nota-${avisoId}`).innerHTML = nuevaNota;
        alert('Evaluación guardada correctamente');
        
    } catch (error) {
        console.error('Error:', error);
        alert('Error al guardar la evaluación');
    }
}