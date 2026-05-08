===========================
Terminales POS Propias
===========================

Este módulo permite restringir el acceso a las terminales POS de Odoo,
asignando cada terminal a un usuario específico.

Características
===============

- Agrega un campo **Usuario asignado** en la configuración de cada terminal POS.
- Agrega un campo **Acceso a Terminal POS** en el formulario de usuarios
  con dos opciones:
  - **Acceso Total a Terminal POS**: el usuario puede ver y operar todas las terminales.
  - **Acceso a Terminal POS Propia**: el usuario solo puede ver y operar la terminal
    que se le ha asignado.
- Al seleccionar una opción, se asigna automáticamente el grupo de seguridad
  correspondiente y se remueve el anterior.

Dependencias
============

- point_of_sale

Grupos de seguridad
===================

- **access_total_pos_terminal**: Acceso total a todas las terminales POS.
- **access_pos_terminal_owner**: Acceso solo a la terminal POS asignada.

Uso
===

1. Ir a *Punto de Venta > Configuración > Punto de Venta*.
2. Seleccionar o crear una terminal.
3. En el campo **Usuario asignado**, seleccionar el usuario propietario.
4. Ir a *Ajustes > Usuarios y Compañías > Usuarios*.
5. Seleccionar un usuario y en la pestaña *Preferencias*,
   elegir el tipo de acceso a terminal POS.
