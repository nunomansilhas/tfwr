def farm_carrots():
	# Primeiro limpa o mapa todo
	for y in range(get_world_size()):
		for x in range(get_world_size()):
			if can_harvest():
				harvest()
			if get_entity_type() != None:
				harvest()
			
			# Movimento em padrão serpentina
			if x < get_world_size() - 1:
				if y % 2 == 0:
					move(East)
				else:
					move(West)
		if y < get_world_size() - 1:
			move(South)
	
	# Agora planta o padrão ideal e faz farm (loop infinito, main.py controla quando parar)
	while True:
		for y in range(get_world_size()):
			for x in range(get_world_size()):
				# Primeiro faz harvest se possível
				if can_harvest():
					harvest()
					# Prepara o solo se necessário
					if get_ground_type() != Grounds.Soil:
						till()
					# Planta Carrot em padrão xadrez
					if (get_pos_x() + get_pos_y()) % 2 == 0:
						plant(Entities.Carrot)
					else:
						plant(Entities.Bush)
				# Se não tiver nada plantado, planta no padrão
				elif get_entity_type() == None:
					if get_ground_type() != Grounds.Soil:
						till()
					
					if (get_pos_x() + get_pos_y()) % 2 == 0:
						plant(Entities.Carrot)
					else:
						plant(Entities.Bush)
				
				# Movimento em padrão serpentina
				if x < get_world_size() - 1:
					if y % 2 == 0:
						move(East)
					else:
						move(West)
			if y < get_world_size() - 1:
				move(South)