	Algoritmo RegistroVentasCafeAndromeda
		// Definimos todas las variables
		Definir nombre_producto Como Caracter
		Definir cantidad Como Real  
		Definir precio_unitario Como Real
		Definir subtotal Como Real
		Definir total_dia Como Real
		Definir continuar Como Caracter
		Definir finalizar Como Caracter
		Definir entrada_valida Como Logico
		
		// definimos e iniciamos el total del día
		total_dia <- 0
		
		Escribir "REGISTRO DE VENTAS - CAFÉ ANDRÓMEDA"
		Escribir ""
		
		// Ciclo principal: registro de pedidos 
		repetir
			Escribir "PEDIDO NUEVO"
			
			// 1. Capturacion y validación del nombre del producto
			repetir
				Escribir "Nombre del producto: "
				Leer nombre_producto
				nombre_producto <- Mayusculas(nombre_producto)  // Lo convertimos a mayúsculas para disminuir errores
				Si Longitud(nombre_producto) = 0 Entonces
					Escribir "Error: El espacio no puede quedar en blanco. Intente nuevamente."
					entrada_valida <- Falso
				Sino
					entrada_valida <- Verdadero
				FinSi
			Hasta Que entrada_valida = Verdadero
			
			// 2. Capturacion y validación de las cantidades (mayor a cero)
			repetir
				Escribir "Cantidad vendida (mayor a 0): "
				Leer cantidad
				Si cantidad <= 0 Entonces
					Escribir "Error: La cantidad proporcionada debe ser un número mayor a cero. Intente nuevamente."
					entrada_valida <- Falso
				Sino
					entrada_valida <- Verdadero
				FinSi
			Hasta Que entrada_valida = Verdadero
			
			// 3. Capturacion y validación del precio unitario (mayor a cero)
			repetir
				Escribir "Precio unitario (mayor a 0):"
				Leer precio_unitario
				Si precio_unitario <= 0 Entonces
					Escribir "Error: El precio no coincide con ningun producto. Intente nuevamente."
					entrada_valida <- Falso
				Sino
					entrada_valida <- Verdadero
				FinSi
			Hasta Que entrada_valida = Verdadero
			
			// Proceso para calcular subtotal y acumular al total del día
			subtotal <- cantidad * precio_unitario
			total_dia <- total_dia + subtotal
			
			// Mostrar subtotal del pedido 
			Escribir "Subtotal de este pedido: $", subtotal
			Escribir ""
			
			// Registro de pedidos consecutivos
			repetir
				Escribir "¿Desea agregar otro producto?: (+/-)"
				Leer continuar
				continuar <- Mayusculas(continuar)
				Si continuar <> "+" Y continuar <> "-" Entonces
					Escribir "Error: Responda (+) para sí o (-) para no."
					entrada_valida <- Falso
				Sino
					entrada_valida <- Verdadero
				FinSi
			Hasta Que entrada_valida = Verdadero
			
		Hasta Que continuar = "-"
		
		// Confirmación antes de finalizar el registro del día
		repetir
			Escribir ""
			Escribir "¿Desea finalizar el dia y ver el total de ventas? (+/-):"
			Leer finalizar
			finalizar <- Mayusculas(finalizar)
			Si finalizar <> "+" Y finalizar <> "-" Entonces
				Escribir "Error: Responda (+) para sí o (-) para no."
				entrada_valida <- Falso
			Sino
				entrada_valida <- Verdadero
			FinSi
		Hasta Que entrada_valida = Verdadero
		
		Si finalizar = "+" Entonces
			
			// Salidas
			Escribir ""
			Escribir "RESUMEN DEL DIA"
			Escribir "Total acumulado de ventas: $", total_dia
			Escribir "Gracias por seguir con nosotros:)."
		Sino
			Escribir "Operación cancelada. El total no se mostrara y se ha guardado con exito su pedido."
		FinSi
    
FinAlgoritmo
