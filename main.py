import hay
import wood
import carrots
import pumpkins

# ===== CONFIGURAÇÃO DE RECURSOS (facilmente alterável) =====
TARGET_HAY = 5000        # Objetivo de hay em storage
TARGET_WOOD = 5000       # Objetivo de wood em storage
TARGET_CARROTS = 5000    # Objetivo de carrots (necessário para pumpkins)
TARGET_PUMPKINS = 5000   # Objetivo de pumpkins

# Custos de recursos
CARROT_COST_WOOD = 4     # Carrots custam 4 wood
CARROT_COST_HAY = 4      # Carrots custam 4 hay
PUMPKIN_COST_CARROTS = 4 # Pumpkins custam 4 carrots por planta

# ===== GESTÃO DE RECURSOS COM FALLBACK =====
while True:
	# 1. HAY - Sempre farmar até objetivo (sem dependências)
	if num_items(Items.Hay) < TARGET_HAY:
		hay.farm_hay()
	
	# 2. WOOD - Farmar até objetivo (sem dependências)
	if num_items(Items.Wood) < TARGET_WOOD:
		wood.farm_wood()
	
	# 3. CARROTS - Verificar se temos recursos suficientes
	if num_items(Items.Carrot) < TARGET_CARROTS:
		# Verificar se temos wood e hay suficientes
		if num_items(Items.Wood) >= CARROT_COST_WOOD and num_items(Items.Hay) >= CARROT_COST_HAY:
			carrots.farm_carrots()
		else:
			# Fallback: farmar mais wood/hay
			if num_items(Items.Wood) < CARROT_COST_WOOD:
				wood.farm_wood()
			if num_items(Items.Hay) < CARROT_COST_HAY:
				hay.farm_hay()
	
	# 4. PUMPKINS - Verificar se temos carrots suficientes
	# Precisamos de 4 carrots por tile, então reservar um buffer
	carrots_needed = get_world_size() * get_world_size() * PUMPKIN_COST_CARROTS
	if num_items(Items.Carrot) >= carrots_needed:
		pumpkins.farm_pumpkins()
	else:
		# Fallback: farmar mais carrots (e seus recursos)
		if num_items(Items.Wood) >= CARROT_COST_WOOD and num_items(Items.Hay) >= CARROT_COST_HAY:
			carrots.farm_carrots()
		else:
			# Farmar recursos base
			if num_items(Items.Wood) < TARGET_WOOD:
				wood.farm_wood()
			if num_items(Items.Hay) < TARGET_HAY:
				hay.farm_hay()