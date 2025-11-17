package tarea4.tarea4.services;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import tarea4.tarea4.models.Aviso;
import tarea4.tarea4.models.AvisoRepository;
import tarea4.tarea4.models.Comuna;
import tarea4.tarea4.models.ComunaRepository;
import tarea4.tarea4.models.NotaRepository;
import java.util.List;
import java.util.Optional;

@Service
public class AvisoService {
    
    @Autowired
    private AvisoRepository avisoRepository;
    
    @Autowired
    private NotaRepository notaRepository;
    
    @Autowired
    private ComunaRepository comunaRepository;
    //Obtener los avisos por ID
    public List<Aviso> obtenerTodosLosAvisos() {
        return avisoRepository.findAllByOrderByIdAsc();
    }
    //calcular el promedio de las notas de un aviso
    public Double calcularPromedioNotas(Long avisoId) {
        List<Double> notas = notaRepository.findByAvisoId(avisoId)
            .stream()
            .map(nota -> nota.getValor().doubleValue())
            .toList();
        
        if (notas.isEmpty()) {
            return null;
        }
        
        return notas.stream()
            .mapToDouble(Double::doubleValue)
            .average()
            .orElse(0.0);
    }
    //obtener el nombre de la comuna a partir del ID
    public String obtenerNombreComuna(Long comunaId) {
        Optional<Comuna> comuna = comunaRepository.findById(comunaId);
        if (comuna.isPresent()) {
            return comuna.get().getNombre();
        } else {
            return "Comuna no encontrada";
        }
    }
}