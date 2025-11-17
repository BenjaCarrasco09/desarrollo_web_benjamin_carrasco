package tarea4.tarea4.models;

import jakarta.persistence.*;
import java.time.LocalDateTime;

//Crear la clase de Aviso con los atributos que teniamos en flask
@Entity
@Table(name = "aviso_adopcion")
public class Aviso {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(name = "fecha_ingreso")
    private LocalDateTime fechaIngreso;
    
    private String sector;
    
    @Column(name = "comuna_id")
    private Long comunaId;
    
    private String tipo;
    private Integer cantidad;
    private Integer edad;
    
    @Column(name = "unidad_medida")
    private String unidadMedida;
    
    //Recolectar la información del aviso
    public Aviso() {}
    
    public Long getId() {
        return id;
    }
    
    public void setId(Long id) {
        this.id = id;
    }
    
    public LocalDateTime getFechaIngreso() {
        return fechaIngreso;
    }
    
    public void setFechaIngreso(LocalDateTime fechaIngreso) {
        this.fechaIngreso = fechaIngreso;
    }
    
    public String getSector() {
        return sector;
    }
    
    public void setSector(String sector) {
        this.sector = sector;
    }
    
    public Long getComunaId() {
        return comunaId;
    }
    
    public void setComunaId(Long comunaId) {
        this.comunaId = comunaId;
    }
    
    public String getTipo() {
        return tipo;
    }
    
    public void setTipo(String tipo) {
        this.tipo = tipo;
    }
    
    public Integer getCantidad() {
        return cantidad;
    }
    
    public void setCantidad(Integer cantidad) {
        this.cantidad = cantidad;
    }
    
    public Integer getEdad() {
        return edad;
    }
    
    public void setEdad(Integer edad) {
        this.edad = edad;
    }
    
    public String getUnidadMedida() {
        return unidadMedida;
    }
    
    public void setUnidadMedida(String unidadMedida) {
        this.unidadMedida = unidadMedida;
    }
}