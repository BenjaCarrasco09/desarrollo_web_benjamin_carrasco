package tarea4.tarea4.controllers;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import tarea4.tarea4.models.Aviso;
import tarea4.tarea4.models.Nota;
import tarea4.tarea4.models.NotaRepository;
import tarea4.tarea4.services.AvisoService;
import java.util.List;

@Controller
public class AvisoController {
    
    @Autowired
    private AvisoService avisoService;
    
    @Autowired
    private NotaRepository notaRepository;
    
    //página principal con la tabla de avisos
    @GetMapping("/")
    public String mostrarAvisos(Model model) {
        List<Aviso> avisos = avisoService.obtenerTodosLosAvisos();
        model.addAttribute("avisos", avisos);
        model.addAttribute("avisoService", avisoService);
        return "index";
    }
    
    //Endpoint para agregar una nueva evaluación
    @PostMapping("/avisos/{avisoId}/evaluar")
    @ResponseBody
    public String agregarEvaluacion(
            @PathVariable Long avisoId,
            @RequestParam String nota) {
        
        try {
            //validación número entero
            Integer notaNum = Integer.parseInt(nota);
            
            //validación nota entre 1 y 7
            if (notaNum < 1 || notaNum > 7) {
                return "ERROR: La nota debe estar entre 1 y 7";
            }
            
            //Crear y guardar la nueva nota
            Nota nuevaNota = new Nota(avisoId, notaNum);
            notaRepository.save(nuevaNota);
            
            //Calcular el nuevo promedio
            Double promedio = avisoService.calcularPromedioNotas(avisoId);
            
            //Devolver el nuevo promedio para actualizar la nota
            if (promedio == null) {
                return "-";
            } else {
                return String.format("%.1f", promedio);
            }
            
        } catch (NumberFormatException e) {
            return "ERROR: La nota debe ser un número entero válido";
        }
    }
}