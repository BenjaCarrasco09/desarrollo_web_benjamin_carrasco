const validateSelect = (select) => {
    if(!select) return false;
    return true
};

const validarSector = (sector) => {
    if(!sector || sector.trim() === "") return true;
    let lengthValid = sector.trim().length <= 100;
    return lengthValid;
};

const validarNombre = (nombre) => {
    if(!nombre) return false;
    let lengthValid = nombre.trim().length >= 3 && nombre.trim().length <= 200;
    return lengthValid;
};

const validarEmail = (email) => {
    if (!email) return false;
    let lengthValid = email.length <= 100;
    let re = /^[\w.]+@[a-zA-Z_]+?\.[a-zA-Z]{2,3}$/;
    let formatoValido = re.test(email);
    return lengthValid && formatoValido;
};

const validarTelefono = (phone) => {
    if (!phone || phone.trim() === "") return true;
    let re = /^\+\d{3}\.\d{8}$/;
    let formatoValido = re.test(phone);
    return formatoValido;
};

const validarContactoEID = (contacto, id) => {
    if (!contacto) return true;
    if (!id || id.trim().length < 4) return false;
    return true;
};

const validarNumber = (numero) => {
  if (!numero) return false;
  return !isNaN(numero) && Number(numero) >= 1;
}

const validarFecha = (fecha) => {
  if (!fecha) return false ;
  const fechaSeleccionada = new Date(fecha);
  const min = document.getElementById("fecha-entrega").min;
  const fechaMinima = new Date(min);
  return fechaSeleccionada >= fechaMinima;
};

const validarDescripcion = (desc) => {
  if(!desc || desc.trim() === "") return true;
}

const validarFotos = () => {
    const fotos = document.querySelectorAll("input[type='file'][name='foto']");
    let cantidadConArchivo = 0;

    fotos.forEach(input => {
        if (input.files.length > 0) {
            cantidadConArchivo=cantidadConArchivo + 1;
        }
    });
    return cantidadConArchivo >= 1 && cantidadConArchivo <= 5;
};


const validateForm = () => {
  // obtener elementos del DOM usando el nombre del formulario.
  let myForm = document.forms["Aviso"];
  let region = myForm["seleccion-region"].value;
  let comuna = myForm["seleccion-comuna"].value;
  let sector = myForm["sector"].value;
  let email = myForm["email"].value;
  let phoneNumber = myForm["phone"].value;
  let name = myForm["nombre"].value;
  let contacto = myForm["contacto"].value;
  let ID = myForm["ID"].value;
  let tipo = myForm["tipo-mascota"].value;
  let cantidad = myForm["cantidad-mascotas"].value;
  let edad = myForm["edad-mascotas"].value;
  let formato = myForm["formato-edad"].value;
  let fecha = myForm["fecha-entrega"].value;
  let desc = myForm["descripcion"].value;



  // variables auxiliares de validación y función.
  let invalidInputs = [];
  let isValid = true;
  const setInvalidInput = (inputName) => {
    invalidInputs.push(inputName);
    isValid &&= false;
  };

  // lógica de validación
  if (!validateSelect(region)) {
    setInvalidInput("Seleccione una región");
  }
  if (!validateSelect(comuna)) {
    setInvalidInput("Seleccione una comuna");
  }
  if (!validarSector(sector)) {
    setInvalidInput("El sector debe tener menos de 100 palabras");
  }
  if (!validarNombre(name)) {
    setInvalidInput("Nombre");
  }
  if (!validarEmail(email)) {
    setInvalidInput("Email");
  }
  if (!validarTelefono(phoneNumber)) {
    setInvalidInput("Número");
  }
  if (!validarContactoEID(contacto, ID)){
    setInvalidInput("ID/URL de contacto");
  }
 if (!validateSelect(tipo)) {
    setInvalidInput("Tipo de mascota");
  }
  if (!validarNumber(cantidad)){
    setInvalidInput("Cantidad de mascotas");
  }
  if (!validarNumber(edad)){
    setInvalidInput("Edad");
  }
  if (!validateSelect(formato)) {
    setInvalidInput("Unidad medida de edad");
  }
  if (!validarFecha(fecha)) {
    setInvalidInput("Fecha de entrega");
  }
  if (!validarDescripcion(desc)) {
    setInvalidInput("Descripcion");
  }
  if (!validarFotos()) {
    setInvalidInput("Agrega fotos (mínimo 1 y máximo 5)");
}

 

  // finalmente mostrar la validación
  let validationBox = document.getElementById("val-box");
  let validationMessageElem = document.getElementById("val-msg");
  let validationListElem = document.getElementById("val-list");
  let formContainer = document.querySelector(".main-container");

  if (!isValid) {
    validationListElem.textContent = "";
    // agregar elementos inválidos al elemento val-list.
    for (input of invalidInputs) {
      let listElement = document.createElement("li");
      listElement.innerText = input;
      validationListElem.append(listElement);
    }
    // establecer val-msg
    validationMessageElem.innerText = "Los siguientes campos son inválidos:";

    // aplicar estilos de error
    validationBox.style.backgroundColor = "#007bff";
    validationBox.style.borderLeftColor = "#140e3eff";

    // hacer visible el mensaje de validación
    validationBox.hidden = false;
  } else {
    // Ocultar el formulario
    myForm.style.display = "none";

    // establecer mensaje de éxito
    validationMessageElem.innerText = "¿Está seguro que desea agregar este aviso de adopción?";
    validationListElem.textContent = "";

    // aplicar estilos de éxito
    validationBox.style.backgroundColor = "#ddffdd";
    validationBox.style.borderLeftColor = "#4CAF50";

    // Agregar botones para enviar el formulario o volver
    let submitButton = document.createElement("button");
    submitButton.innerText = "Si, estoy seguro";
    submitButton.style.marginRight = "10px";
    submitButton.addEventListener("click", () => {
      validationMessageElem.innerText = "Hemos recibido la información de adopción,muchas gracias y suerte!";
      validationListElem.textContent = "";

      let botonPortada = document.createElement("button");
      botonPortada.innerText = "Volver a la portada";
      botonPortada.addEventListener("click", () =>{
        window.location.href = "indextarea1.html";
      });

      validationListElem.appendChild(botonPortada);
      
    });

    let backButton = document.createElement("button");
    backButton.innerText = "No, no estoy seguro, quiero volver al formulario";
    backButton.addEventListener("click", () => {
      // Mostrar el formulario nuevamente
      myForm.style.display = "block";
      validationBox.hidden = true;
    });

    validationListElem.appendChild(submitButton);
    validationListElem.appendChild(backButton);

    // hacer visible el mensaje de validación
    validationBox.hidden = false;
  }
}

let submitBtn = document.getElementById("submit-btn");
submitBtn.addEventListener("click", validateForm);