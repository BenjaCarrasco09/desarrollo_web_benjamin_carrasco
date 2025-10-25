const form = document.getElementById('form-comentario');
const listaComentarios = document.getElementById('lista-comentarios');
const contadorComentarios = document.getElementById('contador-comentarios');

// Obtener el aviso_id de forma más robusta
const avisoId = obtenerAvisoId();

// Cargar comentarios al iniciar la página
if (avisoId) {
    cargarComentarios(avisoId);
}

if (form) { 
    //envio del formulario de forma asincrona
    form.addEventListener('submit', async (evento) => {
        evento.preventDefault();

        const nombre = document.getElementById('nombre').value;
        const texto = document.getElementById('texto').value;

        if (nombre.length < 3 || nombre.length > 80 || texto.length < 5) {
            alert('Por favor, revisa los campos. El nombre debe tener 3-80 caracteres y el comentario al menos 5.');
            return;
        }

        try {
            const respuesta = await fetch(`/comentar/${avisoId}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ nombre: nombre, texto: texto })
            });

            const datos = await respuesta.json();

            if (respuesta.ok && datos.success) {
                //recargar todos los comentarios
                await cargarComentarios(avisoId);
                form.reset();
                
            } else {
                alert(`Error al agregar el comentario: ${datos.message}`);
            }

        } catch (error) {
            console.error('Error:', error);
            alert('Ocurrió un error. Inténtalo de nuevo.');
        }
    });
}

//funcion asincrona para cargar comentarios
async function cargarComentarios(avisoId) {
    try {
        const respuesta = await fetch(`/api-comentarios/${avisoId}`);
        const datos = await respuesta.json();

        if (respuesta.ok && datos.success) {
            mostrarComentarios(datos.comentarios);
        } else {
            console.error('Error al cargar comentarios:', datos.message);
        }
    } catch (error) {
        console.error('Error al cargar comentarios:', error);
    }
}

//función para mostrar comentarios en la lista
function mostrarComentarios(comentarios) {
    listaComentarios.innerHTML = '';
    
    if (comentarios.length === 0) {
        listaComentarios.innerHTML = '<p>Sé el primero en dejar un comentario sobre este aviso.</p>';
        contadorComentarios.textContent = '0';
        return;
    }

    // Agregar cada comentario a la lista usando el template de infoadop.html
    comentarios.forEach(comentario => {
        const comentarioHTML = crearComentarioHTML(comentario);
        listaComentarios.appendChild(comentarioHTML);
    });
    
    contadorComentarios.textContent = comentarios.length.toString();
}

//Función para crear el HTML de un comentario usando el template
function crearComentarioHTML(comentario) {
    //obtener template
    const template = document.getElementById('template-comentario');
    
    // clonar el contenido del template
    const clonar = template.content.cloneNode(true);
    
    //Llenar los datos del comentario
    clonar.querySelector('.comentario-nombre').textContent = comentario.nombre;
    clonar.querySelector('.comentario-fecha').textContent = comentario.fecha;
    clonar.querySelector('.comentario-texto').textContent = comentario.texto;
    
    //retornar el elemento clonado y llenado
    return clonar;
}

// Función para obtener el ID del aviso
function obtenerAvisoId() {
    //intenta obtener de la URL la ruta /info/ID
    const ruta = window.location.pathname;
    const coincidencia = ruta.match(/\/info\/(\d+)/);
    if (coincidencia) {
        return coincidencia[1];
    }
    
    //Si no funciona, intenta obtener del último segmento
    const segmentos = ruta.split('/').filter(segmento => segmento !== '');
    const ultimoSegmento = segmentos[segmentos.length - 1];
    const id = parseInt(ultimoSegmento);
    
    return isNaN(id) ? null : id;
}