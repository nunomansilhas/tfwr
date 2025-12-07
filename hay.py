def farm_hay():
	# Primeiro limpa o mapa todo (remove pumpkins, dead pumpkins, etc.)
	for y in range(get_world_size()):
		for x in range(get_world_size()):
			if can_harvest():
				harvest()
			if get_entity_type() != None:
				harvest()
			
			if x < get_world_size() - 1:
				if y % 2 == 0:
					move(East)
				else:
					move(West)
		if y < get_world_size() - 1:
			move(South)
	
	# Planta grass em tudo
	for y in range(get_world_size()):
		for x in range(get_world_size()):
			if get_entity_type() == None:
				plant(Entities.Grass)
			
			if x < get_world_size() - 1:
				if y % 2 == 0:
					move(East)
				else:
					move(West)
		if y < get_world_size() - 1:
			move(South)
	
	# Harvest e REPLANTA (loop infinito, main.py controla quando parar)
	while True:
		for y in range(get_world_size()):
			for x in range(get_world_size()):
				if can_harvest():
					harvest()
					plant(Entities.Grass)
				
				if x < get_world_size() - 1:
					if y % 2 == 0:
						move(East)
					else:
						move(West)
			if y < get_world_size() - 1:
				move(South)