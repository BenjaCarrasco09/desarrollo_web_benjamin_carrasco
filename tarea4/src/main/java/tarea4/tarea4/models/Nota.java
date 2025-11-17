package tarea4.tarea4.models;

import jakarta.persistence.*;
//Crear la clase de Nota para almacenar las notas de los avisos 
@Entity
@Table(name = "nota")
public class Nota {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(name = "aviso_id")
    private Long avisoId;
    
    @Column(name = "nota")
    private Integer valor;
    
    public Nota() {}
    
    public Nota(Long avisoId, Integer valor) {
        this.avisoId = avisoId;
        this.valor = valor;
    }

    public Long getId() {
        return id;
    }
    
    public void setId(Long id) {
        this.id = id;
    }
    
    public Long getAvisoId() {
        return avisoId;
    }
    
    public void setAvisoId(Long avisoId) {
        this.avisoId = avisoId;
    }
    
    public Integer getValor() {
        return valor;
    }
    
    public void setValor(Integer valor) {
        this.valor = valor;
    }
}