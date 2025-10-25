from flask import Flask, render_template, request, redirect, session, url_for, jsonify
from datetime import datetime
import hashlib, os, random, uuid, time
from flask_cors import cross_origin
from db import SessionLocal, engine
from models.models import Base, Region, Comuna, AvisoAdopcion, Foto, ContactarPor, Comentario
from sqlalchemy.orm import joinedload

app = Flask(__name__)

# Configuración para subir imágenes
UPLOAD_FOLDER = os.path.join("static", "img")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

#rutas principales
#Portada, debe mostrar los ultimos 5 avisos de adopción ingresados
@app.route('/')
def portada():
    with SessionLocal() as session:
        ultimos_avisos = session.query(AvisoAdopcion)\
            .options(
                joinedload(AvisoAdopcion.comuna),
                joinedload(AvisoAdopcion.fotos)
            )\
            .order_by(AvisoAdopcion.fecha_ingreso.desc())\
            .limit(5)\
            .all()
        return render_template('index.html', avisos=ultimos_avisos)

# Agregar aviso de adopción, debe permitir subir varias fotos y seleccionar multiples formas de contacto
@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    session = SessionLocal()
    regiones = session.query(Region).all()
    #Guardar aviso con fecha
    if request.method == 'POST':
        data = request.form
        errores = []

        #Validaciones de requireds
        if not data.get('seleccion-region'):
            errores.append("Seleccione una región")
        if not data.get('seleccion-comuna'):
            errores.append("Seleccione una comuna")
        if not data.get('nombre') or len(data.get('nombre', '').strip()) < 3:
            errores.append("El nombre debe tener al menos 3 caracteres")
        if not data.get('email'):
            errores.append("El email es requerido")
        if not data.get('tipo-mascota'):
            errores.append("Seleccione el tipo de mascota")
        if not data.get('cantidad-mascotas'):
            errores.append("La cantidad es requerida")
        if not data.get('edad-mascotas'):
            errores.append("La edad es requerida")
        if not data.get('formato-edad'):
            errores.append("Seleccione la unidad de medida de edad")
        if not data.get('fecha-entrega'):
            errores.append("La fecha de entrega es requerida")

        # Validaciones de longitud de texto
        if data.get('sector') and len(data.get('sector')) > 100:
            errores.append("El sector no puede tener más de 100 caracteres")
        if data.get('nombre') and len(data.get('nombre')) > 200:
            errores.append("El nombre no puede tener más de 200 caracteres")
        if data.get('email') and len(data.get('email')) > 100:
            errores.append("El email no puede tener más de 100 caracteres")
        if data.get('phone') and len(data.get('phone')) > 15:
            errores.append("El celular no puede tener más de 15 caracteres")

        #validaciones de formato
        import re
        if data.get('email'):
            email_regex = r'^[\w.]+@[a-zA-Z_]+?\.[a-zA-Z]{2,3}$'
            if not re.match(email_regex, data.get('email')):
                errores.append("Formato de email inválido")
        
        if data.get('phone') and data.get('phone').strip():
            phone_regex = r'^\+\d{3}\.\d{8}$'
            if not re.match(phone_regex, data.get('phone')):
                errores.append("Formato de teléfono inválido. Por favor usar: +XXX.XXXXXXXX")

        #Validaciones numéricas
        cantidad_str = data.get('cantidad-mascotas', '')
        if cantidad_str.isdigit():
            cantidad = int(cantidad_str)
            if cantidad < 1:
                errores.append("La cantidad debe ser al menos 1")
        else:
            errores.append("La cantidad debe ser un número válido")
        
        edad_str = data.get('edad-mascotas', '')
        if edad_str.isdigit():
            edad = int(edad_str)
            if edad < 1:
                errores.append("La edad debe ser al menos 1")
        else:
            errores.append("La edad debe ser un número válido")

        # Validación de fecha
        if data.get('fecha-entrega'):
            from datetime import datetime
            try:
                fecha_entrega = datetime.strptime(data.get('fecha-entrega'), '%Y-%m-%dT%H:%M')
                if fecha_entrega < datetime.now():
                    errores.append("La fecha de entrega no puede ser en el pasado")
            except ValueError:
                errores.append("Formato de fecha inválido")

        # Validación de contactos
        contactos_seleccionados = request.form.getlist("contacto")
        if len(contactos_seleccionados) > 5:
            errores.append("Máximo 5 formas de contacto permitidas")
        
        for contacto in contactos_seleccionados:
            id_value = data.get(f"ID_{contacto}")
            if not id_value or len(id_value.strip()) < 4:
                errores.append(f"El ID para {contacto} debe tener al menos 4 caracteres")
            if id_value and len(id_value) > 150:
                errores.append(f"El ID para {contacto} no puede tener más de 150 caracteres")

        # Validación de fotos
        fotos = request.files.getlist("foto")
        fotos_con_archivo = [f for f in fotos if f and f.filename]
        if len(fotos_con_archivo) < 1:
            errores.append("Debe subir al menos 1 foto")
        if len(fotos_con_archivo) > 5:
            errores.append("Máximo 5 fotos permitidas")

        # Validación de opciones válidas
        if data.get('tipo-mascota') and data.get('tipo-mascota') not in ['perro', 'gato']:
            errores.append("Tipo de mascota inválido")
        
        if data.get('formato-edad') and data.get('formato-edad') not in ['meses', 'años']:
            errores.append("Unidad de medida de edad inválida")

        # Si hay errores, mostrar en el template
        if errores:
            session.close()
            return render_template('agregar.html', regiones=regiones, errores=errores)

        # Si pasa todas las validaciones, procesar el formulario
        fecha_entrega = datetime.strptime(
            data.get('fecha-entrega'), '%Y-%m-%dT%H:%M'
        ) if data.get('fecha-entrega') else None

        #Crear nuevo aviso
        nuevo_aviso = AvisoAdopcion(
            fecha_ingreso=datetime.now(),
            comuna_id=int(data.get('seleccion-comuna')),
            sector=data.get('sector'),
            nombre=data.get('nombre'),
            email=data.get('email'),
            celular=data.get('phone'),
            tipo=data.get('tipo-mascota'),
            cantidad=int(data.get('cantidad-mascotas')),
            edad=int(data.get('edad-mascotas')),
            unidad_medida='a' if data.get('formato-edad') == 'años' else 'm',
            fecha_entrega=fecha_entrega,
            descripcion=data.get('descripcion')
        )
        #Guardar el ID del aviso
        session.add(nuevo_aviso)
        session.commit()  

        #guardar fotos
        fotos = request.files.getlist("foto")
        for archivo in fotos:
            if archivo and archivo.filename:
                ruta_completa = os.path.join(app.config["UPLOAD_FOLDER"], archivo.filename)
                archivo.save(ruta_completa)
                nueva_foto = Foto(
                    ruta_archivo="img/" + archivo.filename,
                    nombre_archivo=archivo.filename,
                    aviso_id=nuevo_aviso.id
                )
                session.add(nueva_foto)

        #Guardar formas de contacto
        contactos_seleccionados = request.form.getlist("contacto")
        for contacto in contactos_seleccionados:
            id_value = data.get(f"ID_{contacto}")  
            if id_value:
                nuevo_contacto = ContactarPor(
                    nombre=contacto,
                    identificador=id_value,
                    aviso_id=nuevo_aviso.id
                )
                session.add(nuevo_contacto)

        session.commit()
        session.close()

        return redirect(url_for('exito'))

    session.close()
    return render_template('agregar.html', regiones=regiones)

#Ruta de listado de avisos con paginación
@app.route('/listado')
def listado():
    page = request.args.get('page', 1, type=int)
    per_page = 5

    with SessionLocal() as session:
        total_avisos = session.query(AvisoAdopcion).count()
        total_pages = (total_avisos + per_page - 1) // per_page

        avisos = (session.query(AvisoAdopcion)
                  .options(joinedload(AvisoAdopcion.comuna),
                           joinedload(AvisoAdopcion.fotos))
                  .order_by(AvisoAdopcion.fecha_ingreso.desc())
                  .offset((page - 1) * per_page)
                  .limit(per_page)
                  .all())

        return render_template('listado.html', avisos=avisos, page=page, total_pages=total_pages)

#Ruta para la informacion del aviso, tiene que tener la información del aviso (rellenado en el form)
@app.route('/info/<int:id>')
def infoadop(id):
    with SessionLocal() as session:
        aviso = (
            session.query(AvisoAdopcion)
            .join(Comuna)
            .join(Region)
            .options(
                joinedload(AvisoAdopcion.comuna).joinedload(Comuna.region),
                joinedload(AvisoAdopcion.fotos),
                joinedload(AvisoAdopcion.contactos),
                #Agregamos comentarios (TAREA 3)
                joinedload(AvisoAdopcion.comentarios)
            )
            .filter(AvisoAdopcion.id == id)
            .first()
        )

        if not aviso:
            return "Aviso no encontrado", 404

        return render_template('infoadop.html', aviso=aviso)
    
#Creacion de ruta para agregar comentarios en un aviso (TAREA 3)
@app.route('/comentar/<int:aviso_id>', methods=['POST'])
def comentar(aviso_id):
    db_session = SessionLocal()
    try:
        data = request.json
        if data is None:
            #Debe arrojar error si no recibe JSON
            return jsonify({
                'success': False, 
                'message': 'No se recibieron datos.'
            }), 415 
            
        nombre = data.get('nombre')
        texto = data.get('texto')
    except Exception as e:
        #Errores si no se puede procesar los datos
        return jsonify({
            'success': False, 
            'message': 'Error al procesar los datos de JSON.'
        }), 400

    #Validacion del comentario
    if not (nombre and texto and 3 <= len(nombre) <= 80 and len(texto) >= 5):
        return jsonify({
            'success': False, 
            'message': 'Hay un error en los datos. Revisa nombre (3-80) y texto (min 5).'
        }), 400

    try:
        #Crear comentario
        nuevo_comentario = Comentario(
            nombre=nombre,
            texto=texto,
            fecha=datetime.now(),
            aviso_id=aviso_id
        )
        
        #Guardar el comentario en la data base
        db_session.add(nuevo_comentario)
        db_session.commit()

        #retornar la respuesta de json
        return jsonify({
            'success': True,
            'message': 'Comentario agregado exitosamente.',
            'comentario': {
                'id': nuevo_comentario.id,
                'nombre': nuevo_comentario.nombre,
                'texto': nuevo_comentario.texto,
                'fecha': nuevo_comentario.fecha.strftime('%d-%m-%Y a las %H:%M') 
            }
        }), 201

    except Exception as e:
        db_session.rollback()
        print(f"ERROR al guardar comentario: {e}")
        return jsonify({
            'success': False, 
            'message': 'Error del servidor al guardar el comentario.'
        }), 500
        
    finally:
        db_session.close()

#Ruta para obtener los comentarios de un aviso (Tarea 3)
@app.route('/api-comentarios/<int:aviso_id>', methods=['GET'])
def obtener_comentarios(aviso_id):
    db_session = SessionLocal()
    try:
        #Obtener comentarios del aviso
        comentarios = (
            db_session.query(Comentario)
            .filter(Comentario.aviso_id == aviso_id)
            .order_by(Comentario.fecha.desc())
            .all()
        )
        #formatear los comentarios para JSON
        comentarios_data = []
        for comentario in comentarios:
            comentarios_data.append({
                'id': comentario.id,
                'nombre': comentario.nombre,
                'texto': comentario.texto,
                'fecha': comentario.fecha.strftime('%d-%m-%Y a las %H:%M')
            })
        #Retornar los comentarios en formato JSON
        return jsonify({
            'success': True,
            'comentarios': comentarios_data
        })
    #Manejo de errores    
    except Exception as e:
        print(f"ERROR al obtener comentarios: {e}")
        return jsonify({
            'success': False,
            'message': 'Error al cargar comentarios'
        }), 500
    finally:
        db_session.close()

#Ruta que ayuda a obtener las comunas de una región específica
@app.route('/api/comunas/<int:region_id>')
def obtener_comunas(region_id):
    with SessionLocal() as session:
        comunas = session.query(Comuna).filter_by(region_id=region_id).all()
        return jsonify([{"id": c.id, "nombre": c.nombre} for c in comunas])

#Ruta para que aparezcan las estadistica, pero estas no funcionan dinamicamente    
@app.route('/estadisticas')
def estadisticas():
    return render_template('estadisticas.html')


#Ruta para el gráfico 1 de lineas
@app.route("/estadisticas-linea", methods=["GET"])
@cross_origin(origin="127.0.0.1", supports_credentials=True)
def get_stats_linea():
    try:
        #Recopilar fecha de ingreso de los avisos
        with SessionLocal() as session:
            datos = session.query(AvisoAdopcion.fecha_ingreso).all()

            #Contar avisos por día
            conteo_por_dia = {}
            for (fecha_ingreso,) in datos:
                dia = fecha_ingreso.date()
                conteo_por_dia[dia] = conteo_por_dia.get(dia, 0) + 1

            #Lista de fechas de avisos y sus conteos
            fechas_str = []
            conteos = []
            
            #ordenar por fecha y generar las dos listas:
            for dia, count in sorted(conteo_por_dia.items()):
                #Aqui formateo a string porque el datetime de highcharts no me estaba funcionando
                fecha_formateada = dia.strftime("%Y-%m-%d") 
                fechas_str.append(fecha_formateada)
                conteos.append(count)

            #Retornar el JSON 
            return jsonify({
                'categorias': fechas_str,
                'serie': [{'name': 'Avisos de Adopción', 'data': conteos}]
            })
    #Errores
    except Exception as e:
        print(f"error en get_stats_linea: {e}")
        return jsonify({'error': 'Error de servidor'}), 500
    
#Ruta para el gráfico 2 de torta
@app.route('/estadisticas-torta', methods=['GET'])
@cross_origin(origin="127.0.0.1", supports_credentials=True)
def get_stats_torta():
    try:
        with SessionLocal() as session:
            #Recopilamos el tipo de mascota de todos los avisos
            datos = session.query(AvisoAdopcion.tipo).all()

            #Contamos la cantidad por tipo de mascota
            conteo_por_tipo = {}
            for (tipo,) in datos:
                tipo_arreglado = tipo.lower() if tipo else "desconocido"
                conteo_por_tipo[tipo_arreglado] = conteo_por_tipo.get(tipo_arreglado, 0) + 1

            #Relleno de datos
            datos = []
            
            #Agregar los datos de los tipos de mascota con su conteo
            for tipo, cuenta in conteo_por_tipo.items():
                datos.append({
                    'name': tipo.capitalize(), # Capitalizar el nombre (Perro, Gato)
                    'y': cuenta
                })

            #retornar la data de JSON
            return jsonify([{'name': 'Tipos de Mascota', 'data': datos}])
    #Errores
    except Exception as e:
        print(f"Error en get_stats_torta: {e}")
        return jsonify({'error': 'Error de servidor en gráfico de torta'}), 500
    

#Ruta para el gráfico 3 de barras
@app.route('/estadisticas-barra', methods=['GET'])
@cross_origin(origin="127.0.0.1", supports_credentials=True)
def get_stats_barra():
    try:
        with SessionLocal() as session:
            #Recopilar fecha de ingreso y tipo de mascota de los avisos
            datos = session.query(AvisoAdopcion.fecha_ingreso, AvisoAdopcion.tipo).all()
            #Contar avisos por mes y tipo de mascota
            conteo_agrupado = {}
            meses_unicos = set()
            #Formatear los meses y agregar a la lista de meses
            for fecha, tipo in datos:
                mes_anio = fecha.strftime("%Y-%m") 
                meses_unicos.add(mes_anio)
                
             #Contar los avisos agrupados por tipo y mes   
                tipo_mayus = tipo.capitalize()
                
                if tipo_mayus not in conteo_agrupado:
                    conteo_agrupado[tipo_mayus] = {}
                
                conteo_agrupado[tipo_mayus][mes_anio] = conteo_agrupado[tipo_mayus].get(mes_anio, 0) + 1

            #Ordenar los meses únicos
            categorias_meses = sorted(list(meses_unicos))
            
            #Lista vacia de la serie
            series_highcharts = []
            
            #tipos de mascotas
            tipos_a_mostrar = ['Gato', 'Perro'] 
            #Agregar los datos por tipo de mascota y mes
            for tipo in tipos_a_mostrar:
                conteo_por_mes = conteo_agrupado.get(tipo, {})
                data_puntos = []
                
                for mes in categorias_meses:
                    data_puntos.append(int(conteo_por_mes.get(mes, 0))) 
                
                series_highcharts.append({
                    'name': tipo,
                    'data': data_puntos
                })

            #Retornar JSON
            return jsonify({
                'categorias': categorias_meses,
                'series': series_highcharts
            })
    #Errores
    except Exception as e:
        print(f"Error en get_stats_barra: {e}")
        return jsonify({'error': 'Error de servidor en gráfico de barras'}), 500

if __name__ == '__main__':
    app.run(debug=True)
