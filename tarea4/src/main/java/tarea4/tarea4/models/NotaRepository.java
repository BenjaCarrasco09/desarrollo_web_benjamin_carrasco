package tarea4.tarea4.models;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;
import java.util.List;

@Repository
public interface NotaRepository extends JpaRepository<Nota, Long> {
    
    //Encontrar todas las notas de un aviso específico
    List<Nota> findByAvisoId(Long avisoId);
    
    //Contar cuántas notas tiene un aviso para sacar el promedio
    Long countByAvisoId(Long avisoId);
}