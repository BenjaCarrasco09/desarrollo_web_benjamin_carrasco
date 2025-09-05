const agregarFoto = () => {
    const botonAgregar = document.getElementById("agregar-foto");
    const fotos = document.getElementById("foto").parentNode;
    let contador = document.querySelectorAll("input[type='file'][name='foto']").length;

    if (contador < 5) {
            const nuevoInput = document.createElement("input");
            nuevoInput.type = "file";
            nuevoInput.name = "foto";
            nuevoInput.accept = "image/*";
            fotos.insertBefore(nuevoInput, botonAgregar);
        } else {
            alert("Maximo de fotos alcanzado");
        } 
};

document.getElementById("agregar-foto").addEventListener("click", agregarFoto);


