//HIGHCHARTS DEL GRAFICO 1
Highcharts.chart('container-linea', {
    chart: {
        type: 'line'
    },
    title: {
        text: ''
    },
    xAxis: {
        //voy a tener que usar category porque las fechas son strings desde el backend para poder mostrar los dias
        type: 'category', 
        categories: [], 
        title: {
            text: 'Fecha de Ingreso'
        }
    },
    yAxis: {
        title: {
            text: 'Número de Avisos'
        },
        min: 0
    },
    tooltip: {
        pointFormat: 'Fecha: <b>{point.category}</b><br/>Avisos: <b>{point.y}</b>',
        shared: false
    },
    legend: {
        enabled: true
    },
    series: [{ 
        name: 'Avisos de Adopción',
        data: [] 
    }]
});

//uso fetch para cargar y actualizar el gráfico como en el aux 8
fetch('http://127.0.0.1:5000/estadisticas-linea')
    .then(respuesta => {
        if (!respuesta.ok) {
            throw new Error(`Error HTTP: ${respuesta.status}`);
        }
        return respuesta.json(); 
    })
    .then(datos => {
        
        const chart = Highcharts.charts.find(
            (chart) => chart && chart.renderTo.id === 'container-linea'
        );

        if (chart) {
            chart.update({
                //Se actualiza el eje X con las categorías
                xAxis: {
                    categories: datos.categorias 
                },
                //reemplazamos la serie vacía con los datos reales
                series: datos.serie 
            }, true);
        }
    })
    .catch(error => {
        console.error('Error al cargar el gráfico de líneas:', error);
        //mostrar error si la carga falla
    });

// SEGUNDO GRAFICO.

Highcharts.chart('container-torta', {
    chart: {
        type: 'pie'
    },
    title: {
        text: ''
    },
    plotOptions: {
        pie: {
            allowPointSelect: true,
            cursor: 'pointer',
            dataLabels: {
                enabled: true,
                format: '<b>{point.name}</b>: {point.percentage:.1f} %'
            }
        }
    },
    series: [{
        name: 'Avisos',
        colorByPoint: true,
        data: [] 
    }]
});

//cargamos y rellenamos grafico
fetch('http://127.0.0.1:5000/estadisticas-torta')
    .then(respuesta => {
        if (!respuesta.ok) {
            throw new Error(`Error HTTP: ${respuesta.status}`);
        }
        return respuesta.json(); 
    })
    .then(datos => {
        
        const chart = Highcharts.charts.find(
            (chart) => chart && chart.renderTo.id === 'container-torta'
        );
       
        if (chart) {
            chart.update({
                series: datos
            }, true);
        }
    })
    .catch(error => {
        console.error('Error al cargar el gráfico de torta:', error);
        document.getElementById('container-torta').innerHTML = 
            '<p style="text-align: center; color: red;">No se pudieron cargar los datos del gráfico de torta.</p>';
    });


// TERCER GRAFICO
Highcharts.chart('container-barra', { 
    chart: {
        type: 'column' 
    },
    title: {
        text: ''
    },
    xAxis: {
        type: 'category',
        categories: [], 
        title: {
            text: 'Mes de Ingreso (Año-Mes)'
        },
        crosshair: true
    },
    yAxis: {
        min: 0,
        title: {
            text: 'Número de Avisos'
        }
    },
    tooltip: {
        headerFormat: '<span style="font-size:10px">{point.key}</span><table>',
        pointFormat: '<tr><td style="color:{series.color};padding:0">{series.name}: </td>' +
                     '<td style="padding:0"><b>{point.y}</b></td></tr>',
        footerFormat: '</table>',
        shared: true,
        useHTML: true
    },
    plotOptions: {
        column: {
            pointPadding: 0.2,
            borderWidth: 0
        }
    },
    series: [{  
        name: 'Perros',
        data: []
    }, {
        name: 'Gatos', 
        data: []
    }]
});

fetch('http://127.0.0.1:5000/estadisticas-barra')
    .then(respuesta => {
        if (!respuesta.ok) {
            throw new Error(`Error HTTP: ${respuesta.status}`);
        }
        return respuesta.json();
    })
    .then(datos => {
        if (!datos || !datos.series || !datos.categorias) {
            throw new Error("Datos JSON incompletos");
        }
        const chart = Highcharts.charts.find(
            chart => chart && chart.renderTo.id === 'container-barra'
        );
       
        if (chart) {
            chart.update({
                xAxis: {
                    categories: datos.categorias
                },
                series: datos.series
            }, true); 
        }
    })
    .catch(error => {
        console.error('Error al cargar el gráfico de barras:', error);
        document.getElementById('container-barra').innerHTML = 
            '<p style="text-align: center; color: red;">No se pudieron cargar los datos del gráfico de barras.</p>';
    });