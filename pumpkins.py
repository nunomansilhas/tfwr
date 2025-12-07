def farm_pumpkins():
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
	
	# Agora planta pumpkins e faz farm (sem limite, continua sempre)
	# 1 pumpkin custa 4 carrots (consomem automaticamente ao plantar)
	# 20% chance de morrer quando crescer (dead pumpkins não dão can_harvest)
	# Objetivo: preencher grid toda e só depois harvest
	while True:
		all_ready = False
		
		# Loop até todas as posições estarem prontas (can_harvest = True)
		while not all_ready:
			all_ready = True
			
			# Verifica se temos carrots suficientes para continuar
			if num_items(Items.Carrot) < 4:
				# Sem carrots suficientes, sai da função para voltar a farmar carrots
				return
			
			# Percorre o mapa em padrão serpentina
			for y in range(get_world_size()):
				for x in range(get_world_size()):
					# Prepara o solo se necessário
					if get_ground_type() != Grounds.Soil:
						till()
					
					# Verifica se pode fazer harvest (pumpkin vivo e crescido)
					if can_harvest():
						# Está pronto! Não faz nada, só continua
						pass
					else:
						# Não pode harvest = ou está vazio, ou morreu, ou ainda não cresceu
						# Em qualquer caso, planta/replanta
						if num_items(Items.Carrot) >= 4:
							# Plantar remove dead pumpkins automaticamente
							plant(Entities.Pumpkin)
							# Marca que ainda não está tudo pronto
							all_ready = False
						else:
							# Sem carrots, para e volta ao main
							return
					
					# Movimento em padrão serpentina
					if x < get_world_size() - 1:
						if y % 2 == 0:
							move(East)
						else:
							move(West)
				if y < get_world_size() - 1:
					move(South)
		
		# AGORA TODAS AS POSIÇÕES TÊM PUMPKINS PRONTOS (can_harvest = True)
		# Colhe o mega pumpkin inteiro de uma vez E JÁ REPLANTA
		for y in range(get_world_size()):
			for x in range(get_world_size()):
				if can_harvest():
					harvest()
					# Logo após harvest, planta imediatamente
					if num_items(Items.Carrot) >= 4:
						plant(Entities.Pumpkin)
					else:
						# Sem carrots, para e volta ao main
						return
				
				# Movimento em padrão serpentina
				if x < get_world_size() - 1:
					if y % 2 == 0:
						move(East)
					else:
						move(West)
			if y < get_world_size() - 1:
				move(South)