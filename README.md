# Trabajo Práctico Integrador - Organización Empresarial

# 🤖 ChatBot para la Gestión de Solicitudes de Vacaciones.

## 👥 Integrantes:
- Juan Ignacio Escalso 
- Javier Alejandro Andrades Pinto

## 📖 Descripción del Proyecto:
La problemática identificada en la organización se encuentra en el proceso de gestión de solicitudes de vacaciones de los empleados. Actualmente, dicho proceso se realiza de forma manual mediante correos electrónicos y mensajes de WhatsApp enviados al área de Recursos Humanos, lo cual genera demoras, errores y duplicación de trabajo administrativo entre otras ineficiencias, además la falta de automatización en este proceso provoca una complicación a la hora del seguimiento del estado de cada solicitud.

Para la optimización de este proceso se propone el desarrollo e implementación de un ChatBot para la gestión automatizada de solicitudes de vacaciones. El mismo actuará como intermediario entre empleados, recursos humanos y el/los supervisor/es agilizando las solicitudes y reduciendo las tareas manuales.

## 🔄 Relación con BPMN 2.0:
Se elaboraron dos diagramas.

### AS-IS 
Representa el proceso actual de gestión de vacaciones, realizado manualmente mediante correos electrónicos, mensajes y actualización de registros por parte del área de Recursos Humanos.

### TO-BE
Representa el proceso optimizado mediante la incorporación del chatbot, automatizando validaciones, consultas de datos, registro de solicitudes y notificaciones a los empleados.

La lógica implementada en el código mantiene coherencia con los puntos de decisión (Gateways) definidos en el BPMN:

- Validación de existencia del empleado.
- Verificación de disponibilidad de días de vacaciones.
- Aprobación o rechazo de la solicitud por parte del supervisor.

### ⚙️ Tecnologías Utilizadas:

- Python
- Git
- GitHub
- Bizagi Modeler

### ✅ Funcionalidades del ChatBot:
- Validación de empleados.
- Consulta de saldo disponible de vacaciones.
- Registro de solicitudes.
- Gestión de aprobación o rechazo.
- Actualización de registros.
- Notificación del resultado al usuario.
- Manejo de errores y validación de entradas.
- Gestión de estados mediante Máquina de Estados.

### 🚀 Cómo ejecutar el ChatBot:
1. Clonar el repositorio 
    git clone https://github.com/ignaescalso/TPI-OE-Andrades-Javier-Escalso-Juan-Ignacio.git
2. Ingresar al directorio del proyecto
    cd TPI-OE-Andrades-Javier-Escalso-Juan-Ignacio
3. Ejecutar el programa
    python main.py
