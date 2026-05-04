import pygame
import random
import sys

pygame.init()
pygame.mouse.set_visible(False)

#pantalla = pygame.display.set_mode((1024, 768))
#================CONFIGURACION DE PANTALLA================
pantalla = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
clock = pygame.time.Clock()
ancho, alto = pantalla.get_size()
alto_piso = 250
tope_piso = 40
fuente_tiempo = pygame.font.Font("Resources/Fonts/BoldPixels.ttf", 54)

#================CARGAR IMAGENES================
# Cargar imagenes de fondo
fondo_surface = pygame.image.load("Resources/Fondos/BackGround.png")
piso_surface = pygame.image.load("Resources/Fondos/Floor2.png")
# Cargar imagenes de UI
perfil_surface = pygame.image.load("Resources/UI/Perfil.png")
vida_llena_surface = pygame.image.load("Resources/UI/Heart.png")
vida_vacia_surface = pygame.image.load("Resources/UI/NoHeart.png")
barra_habilidad = pygame.image.load("Resources/UI/BarraHabilidad.png").convert_alpha()
puntero_surface = pygame.image.load("Resources/UI/Puntero.png")
pause_surface = pygame.image.load("Resources/UI/Pause.png")
play_surface = pygame.image.load("Resources/UI/Play.png")
exit_surface = pygame.image.load("Resources/UI/Salir.png")
restart_surface = pygame.image.load("Resources/UI/Restart.png")
options_surface = pygame.image.load("Resources/UI/Menu.png")
dificultad_surface = pygame.image.load("Resources/UI/Dificultad.png")
facil_surface = pygame.image.load("Resources/UI/Facil.png")
normal_surface = pygame.image.load("Resources/UI/Normal.png")
dificil_surface = pygame.image.load("Resources/UI/Dificil.png")
# Cargar imagenes Personaje
personaje_surface = pygame.image.load("Resources/Personajes/Personaje.png")
correr1_surface = pygame.image.load("Resources/Personajes/Correr1.png")
correr2_surface = pygame.image.load("Resources/Personajes/Correr2.png")
correr3_surface = pygame.image.load("Resources/Personajes/Correr3.png")
correr4_surface = pygame.image.load("Resources/Personajes/Correr4.png")
salto1_surface = pygame.image.load("Resources/Personajes/Salto1.png")
salto2_surface = pygame.image.load("Resources/Personajes/Salto2.png")
salto3_surface = pygame.image.load("Resources/Personajes/Salto3.png")
salto4_surface = pygame.image.load("Resources/Personajes/Salto4.png")
salto5_surface = pygame.image.load("Resources/Personajes/Salto5.png")
salto6_surface = pygame.image.load("Resources/Personajes/Salto6.png")
caida1_surface = pygame.image.load("Resources/Personajes/Caida1.png")
caida2_surface = pygame.image.load("Resources/Personajes/Caida2.png")
caida3_surface = pygame.image.load("Resources/Personajes/Caida3.png")
caida4_surface = pygame.image.load("Resources/Personajes/Caida4.png")
caida5_surface = pygame.image.load("Resources/Personajes/Caida5.png")
caida6_surface = pygame.image.load("Resources/Personajes/Caida6.png")
caida_rapida_img = pygame.image.load("Resources/Personajes/CaidaRapida.png")
dash1_surface = pygame.image.load("Resources/Personajes/Dash1.png")
dash2_surface = pygame.image.load("Resources/Personajes/Dash2.png")
dash3_surface = pygame.image.load("Resources/Personajes/Dash3.png")
dash4_surface = pygame.image.load("Resources/Personajes/Dash4.png")
dash5_surface = pygame.image.load("Resources/Personajes/Dash5.png")
dash6_surface = pygame.image.load("Resources/Personajes/Dash6.png")
damage1_surface = pygame.image.load("Resources/Personajes/Damage1.png")
damage2_surface = pygame.image.load("Resources/Personajes/Damage2.png")
damage3_surface = pygame.image.load("Resources/Personajes/Damage3.png")
damage4_surface = pygame.image.load("Resources/Personajes/Damage4.png")
muerte1_surface = pygame.image.load("Resources/Personajes/Muerte1.png")
muerte2_surface = pygame.image.load("Resources/Personajes/Muerte2.png")
muerte3_surface = pygame.image.load("Resources/Personajes/Muerte3.png")
muerte4_surface = pygame.image.load("Resources/Personajes/Muerte4.png")
muerte5_surface = pygame.image.load("Resources/Personajes/Muerte5.png")
muerte6_surface = pygame.image.load("Resources/Personajes/Muerte6.png")
muerte7_surface = pygame.image.load("Resources/Personajes/Muerte7.png")
muerte8_surface = pygame.image.load("Resources/Personajes/Muerte8.png")
muerte9_surface = pygame.image.load("Resources/Personajes/Muerte9.png")
muerte10_surface = pygame.image.load("Resources/Personajes/Muerte10.png")
ataque1_surface = pygame.image.load("Resources/Personajes/Ataque1.png")
ataque2_surface = pygame.image.load("Resources/Personajes/Ataque2.png")
ataque3_surface = pygame.image.load("Resources/Personajes/Ataque3.png")
ataque4_surface = pygame.image.load("Resources/Personajes/Ataque4.png")
ataque5_surface = pygame.image.load("Resources/Personajes/Ataque5.png")
ataque6_surface = pygame.image.load("Resources/Personajes/Ataque6.png")
ataque7_surface = pygame.image.load("Resources/Personajes/Ataque7.png")
# Cargar imagenes Enemigos
bat_fly_surface = pygame.image.load("Resources/Personajes/Enemigos/BatFly.png").convert_alpha()
bat_attack_surface = pygame.image.load("Resources/Personajes/Enemigos/BatAttack.png").convert_alpha()
bat_die_surface = pygame.image.load("Resources/Personajes/Enemigos/BatDie.png").convert_alpha()
meteorito1_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_0.png")
meteorito2_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_1.png")
meteorito3_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_2.png")
meteorito4_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_3.png")
meteorito5_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_4.png")
meteorito6_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_5.png")
meteorito7_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_6.png")
meteorito8_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_7.png")
meteorito9_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_8.png")
meteorito10_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_9.png")
meteorito11_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_10.png")
meteorito12_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_11.png")
meteorito13_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_12.png")
meteorito14_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_13.png")
meteorito15_surface = pygame.image.load("Resources/Personajes/Enemigos/Meteorito/1_14.png")

#================ARREGLOS DE IMAGENES PARA ANIMACIÓN================
correr_frames = [correr1_surface, correr2_surface, correr3_surface, correr4_surface]
saltar_frames = [salto1_surface, salto2_surface, salto3_surface, salto4_surface, salto5_surface, salto6_surface]
caida_frames = [caida1_surface, caida2_surface, caida3_surface, caida4_surface, caida5_surface, caida6_surface]
dash_frames = [dash1_surface, dash2_surface, dash3_surface, dash4_surface, dash5_surface, dash6_surface]
damage_frames = [damage1_surface, damage2_surface, damage3_surface, damage4_surface]
muerte_frames = [muerte1_surface, muerte2_surface, muerte3_surface, muerte4_surface, muerte5_surface, muerte6_surface, muerte7_surface, muerte8_surface, muerte9_surface, muerte10_surface]
ataque_frames = [ataque1_surface, ataque2_surface, ataque3_surface, ataque4_surface, ataque5_surface, ataque6_surface, ataque7_surface]
barra_frames = []
for i in range(5):
    frame = barra_habilidad.subsurface((i * 48, 0, 48, 16))
    barra_frames.append(frame)
bat_fly_frames = []
for i in range(9):
    frame = bat_fly_surface.subsurface((i * 64, 0, 64, 64))
    bat_fly_frames.append(frame)
bat_attack_frames = []
for i in range(8):
    frame = bat_attack_surface.subsurface((i * 64, 0, 64, 64))
    bat_attack_frames.append(frame)
bat_die_frames = []
for i in range(11):
    frame = bat_die_surface.subsurface((i * 64, 0, 64, 64))
    bat_die_frames.append(frame)
meteorito_frames = [meteorito1_surface, meteorito2_surface, meteorito3_surface, meteorito4_surface, meteorito5_surface, meteorito6_surface, meteorito7_surface, meteorito8_surface, meteorito9_surface, meteorito10_surface, meteorito11_surface, meteorito12_surface, meteorito13_surface, meteorito14_surface, meteorito15_surface]

#================ESCARLAR IMAGENES================
# Escalar imagenes fondo
fondo = pygame.transform.scale(fondo_surface, (ancho, alto))
piso = pygame.transform.scale(piso_surface, (ancho, alto_piso))
# Escalar imagenes UI
perfil_surface = pygame.transform.scale(perfil_surface, (150, 150))
vida_llena_surface = pygame.transform.scale(vida_llena_surface, (40, 40))
vida_vacia_surface = pygame.transform.scale(vida_vacia_surface, (40, 40))
barra_habilidad = pygame.transform.scale(barra_habilidad, (200, 100))
puntero_surface = pygame.transform.scale(puntero_surface, (50, 50))
pause_surface = pygame.transform.scale(pause_surface, (100, 100))
play_surface = pygame.transform.scale(play_surface, (150, 150))
exit_surface = pygame.transform.scale(exit_surface, (150, 150))
restart_surface = pygame.transform.scale(restart_surface, (150, 150))
options_surface = pygame.transform.scale(options_surface, (150, 150))
dificultad_surface = pygame.transform.scale(dificultad_surface, (350, 110))
facil_surface = pygame.transform.scale(facil_surface, (180, 90))
normal_surface = pygame.transform.scale(normal_surface, (180, 90))
dificil_surface = pygame.transform.scale(dificil_surface, (180, 90))
# Escalar imagenes personaje
personaje = pygame.transform.scale(personaje_surface, (100, 100))
correr_frames = [pygame.transform.scale(f, (100, 100)) for f in correr_frames]
salto_frames = [pygame.transform.scale(f, (100, 100)) for f in saltar_frames]
caida_frames = [pygame.transform.scale(f, (100, 100)) for f in caida_frames]
caida_rapida_escalar = pygame.transform.scale(caida_rapida_img, (100, 100))
dash_frames = [pygame.transform.scale(f, (100, 100)) for f in dash_frames]
muerte = [pygame.transform.scale(f, (100, 100)) for f in muerte_frames]
damage = [pygame.transform.scale(f, (100, 100)) for f in damage_frames]
ataque = [pygame.transform.scale(f, (100, 100)) for f in ataque_frames]
barra = [pygame.transform.scale(f, (200, 100)) for f in barra_frames]
# Escalar imagenes enemigos
bat_fly = [pygame.transform.scale(f, (200, 200)) for f in bat_fly_frames]
bat_attack = [pygame.transform.scale(f, (200, 200)) for f in bat_attack_frames]
bat_die = [pygame.transform.scale(f, (200, 200)) for f in bat_die_frames]
meteorito = [pygame.transform.scale(f, (100, 100)) for f in meteorito_frames]


#================VOLTEAR IMAGENES A LA IZQUIERDA================
personaje_izq = pygame.transform.flip(personaje, True, False)
correr_izq = [pygame.transform.flip(f, True, False) for f in correr_frames]
salto_izq_frames = [pygame.transform.flip(f, True, False) for f in salto_frames]
caida_izq_frames = [pygame.transform.flip(f, True, False) for f in caida_frames]
caida_rapida_izq = pygame.transform.flip(caida_rapida_escalar, True, False)
dash_izq_frames = [pygame.transform.flip(f, True, False) for f in dash_frames]
muerte_izq = [pygame.transform.flip(f, True, False) for f in muerte]
damage_izq = [pygame.transform.flip(f, True, False) for f in damage]
ataque_izq = [pygame.transform.flip(f, True, False) for f in ataque]
bat_fly_izq = [pygame.transform.flip(f, True, False) for f in bat_fly]
bat_attack_izq = [pygame.transform.flip(f, True, False) for f in bat_attack]
bat_die_izq = [pygame.transform.flip(f, True, False) for f in bat_die]

#================VARIABLES DEL JUEGO================
# Personaje
estado_personaje = "VIVO"
jugador_rect = personaje.get_rect()
jugador_rect.x = ancho // 2 - 50
jugador_rect.y = alto - alto_piso - jugador_rect.height + tope_piso
vida = 3
x_velocidad = 9
y_velocidad = 0
gravedad = 0.9
salto_fuerza = -19
frame_actual = 0
frame_SC = 0
mirando_derecha = True
saltando = False
caida_rapida = False
doble_Salto = False
#Daño
colision_jugador_bat = False
daño_activo = False
daño_duracion = 500
daño_tiempo = 0
cooldown_daño = 1000
ultimo_daño = 0
daño_frame = 0 
mostrar_golpe = False
tiempo_golpe = 0
duracion_golpe = 500
frame_muerte = 0
tiempo_muerte = 0
# Dash
dash_activo = False
dash_velocidad = 20
dash_duracion = 200  
dash_tiempo = 0
cooldown_dash = 500
ultimo_dash = 0
dash_frame = 0 
# UI Rect's
pausado = False
pause_rect = pause_surface.get_rect()
pause_rect.x = ancho - pause_rect.width - 10
pause_rect.y = 10
x_mouse = 0
y_mouse = 0
play_rect = play_surface.get_rect()
exit_rect = exit_surface.get_rect()
restart_rect = restart_surface.get_rect()
options_rect = options_surface.get_rect()
facil_rect = facil_surface.get_rect()
normal_rect = normal_surface.get_rect()
dificil_rect = dificil_surface.get_rect()
# Estados Juego
estado_juego = "MENU"  # "MENU", "JUGANDO", "PAUSADO", "MUERTO"
# Dificultad de los enemigos
dificultad = "NORMAL"  # "FACIL", "NORMAL", "DIFICIL"

#================FUNCIONES DEL JUEGO================
# Reiniciar juego
def reiniciar_juego():
    global jugador_rect, vida, y_velocidad, saltando, dash_activo, frame_actual, frame_SC, tiempo_inicio, estado_personaje, estado_juego
    jugador_rect.x = ancho // 2
    jugador_rect.y = alto - alto_piso - jugador_rect.height + tope_piso
    vida = 3
    y_velocidad = 0
    saltando = False
    dash_activo = False
    frame_actual = 0
    frame_SC = 0
    estado_personaje = "VIVO"
    estado_juego = "JUGANDO"
    tiempo_inicio = pygame.time.get_ticks() 
    bats.clear()
    meteoritos.clear()
# Blur surface
def blur_surface(surface, scale=0.2):
    size = surface.get_size()
    small = pygame.transform.smoothscale(
        surface,
        (int(size[0]*scale), int(size[1]*scale))
    )
    return pygame.transform.smoothscale(small, size)
# Oscurecer surface
def oscurecer_surface(surface, intensidad=120):
    sombra = pygame.Surface(surface.get_size(), pygame.SRCALPHA)
    sombra.fill((0, 0, 0, intensidad))
    nueva = surface.copy()
    nueva.blit(sombra, (0, 0))
    return nueva
# Crear Muercielago
def crear_bat():
    lado = random.choice(["izq", "der"])
    if lado == "izq":
        x = -100
        dir = 1
    else:
        x = ancho + 100
        dir = -1
    y_min = jugador_rect.y + 30
    y_max = alto // 2
    y = random.randint(y_max, y_min) if y_min > y_max else random.randint(y_min, y_max)
    rect = bat_fly[0].get_rect(center=(x, y))
    bats.append({
        "rect": rect,
        "dir": dir,
        "vel": random.randint(vel_min, int(vel_max_actual)),
        "vivo": True,
        "atacando": False,
        "muriendo": False,
        "fly_frame": 0,
        "attack_frame": 0,
        "die_frame": 0,
        "attack_time": 0,
        "attack_delay": 0,
        "attack_wait": 0,
        "hit_aplicado": False  
    })
# Crear Meteorito
def crear_meteorito():
    x = random.randint(0, ancho)
    y = -100
    rect = meteorito[0].get_rect(center=(x, y))
    meteoritos.append({
        "rect": rect,
        "vel": random.randint(vel_min, int(vel_max_actual)),
        "frame": 0,
        "frame_speed": 0.2,
        "vivo": True
    })
# Aplicar dificultad
def aplicar_dificultad():
    global spawn_cooldown_bat_base, vel_min, vel_max, spawn_cooldown_meteorito_base
    if dificultad == "FACIL":
        spawn_cooldown_bat_base = 1800
        spawn_cooldown_meteorito_base = 2000
        vel_min = 1
        vel_max = 3
    elif dificultad == "NORMAL":
        spawn_cooldown_bat_base = 1200
        spawn_cooldown_meteorito_base = 1500
        vel_min = 2
        vel_max = 5
    elif dificultad == "DIFICIL":
        spawn_cooldown_bat_base = 800
        spawn_cooldown_meteorito_base = 1000
        vel_min = 3
        vel_max = 7
aplicar_dificultad()
tiempo_inicio = pygame.time.get_ticks()
spawn_minimo = 400
vel_max_limite = 10


#================ENEMIGOS VARIABLES================
bats = []
meteoritos = []
spawn_timer_bat = 0
spawn_timer_meteorito = 0
spawn_cooldown = spawn_cooldown_bat_base
spawn_cooldown_meteorito = spawn_cooldown_meteorito_base
spawn_minimo = 400
spawn_minimo_meteorito = 300
vel_max_actual = vel_max

#================TIEMPO================
tiempo_texto = "00:00"


#================JUEGO================
running = True
while running:
    moviendo = False 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        #================CONTROLES================
        # ESC - Pausar/Reanudar
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if estado_juego == "JUGANDO":
                    estado_juego = "PAUSE"
                elif estado_juego == "PAUSE":
                    estado_juego = "JUGANDO"
                elif estado_juego == "MUERTO":
                    estado_juego = "PAUSE"
        # Controles de especiales
        if estado_juego == "JUGANDO":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and not saltando:
                    y_velocidad = salto_fuerza
                    saltando = True    
                if event.key == pygame.K_LSHIFT:
                    tiempo_actual = pygame.time.get_ticks()
                    if tiempo_actual - ultimo_dash > cooldown_dash:
                        dash_activo = True
                        dash_tiempo = tiempo_actual
                        ultimo_dash = tiempo_actual
                        dash_frame = 0 
                if not doble_Salto:
                    if event.key == pygame.K_SPACE and saltando:
                        y_velocidad = salto_fuerza
                        doble_Salto = True
        # Click en botones
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if estado_juego in ("JUGANDO", "MUERTO"):
                if pause_rect.collidepoint(x, y):
                    estado_juego = "PAUSE"
            if estado_juego in ("MENU", "PAUSE", "MUERTO"): 
                if play_rect.collidepoint(x, y):
                    if vida <= 0:
                        reiniciar_juego()
                    else:
                        estado_juego = "JUGANDO"
                if exit_rect.collidepoint(x, y):
                    running = False
                if options_rect.collidepoint(x, y):
                    estado_juego = "OPTIONS"
            if estado_juego == "PAUSE":
                if restart_rect.collidepoint(x, y):
                    reiniciar_juego()
                    estado_juego = "JUGANDO"
            # Selección de dificultad
            if estado_juego == "OPTIONS":
                if facil_rect.collidepoint(x, y):
                    dificultad = "FACIL"
                    aplicar_dificultad()
                    reiniciar_juego()
                    estado_juego = "PAUSE"
                if normal_rect.collidepoint(x, y):
                    dificultad = "NORMAL"
                    aplicar_dificultad()
                    reiniciar_juego()
                    estado_juego = "PAUSE"
                if dificil_rect.collidepoint(x, y):
                    dificultad = "DIFICIL"
                    aplicar_dificultad()
                    reiniciar_juego()
                    estado_juego = "PAUSE"

    # ================LÓGICA DEL JUEGO================
    if estado_juego == "JUGANDO" and vida > 0:
        spawn_timer_bat += clock.get_time()
        spawn_timer_meteorito += clock.get_time()
        # Crear Muercielagos
        if spawn_timer_bat > spawn_cooldown:
            crear_bat()
            spawn_timer_bat = 0
        # Crear meteoritos
        if spawn_timer_meteorito > spawn_cooldown_meteorito:
            crear_meteorito()
            spawn_timer_meteorito = 0
        # Calcular tiempo transcurrido
        tiempo_actual = pygame.time.get_ticks()
        tiempo_transcurrido = (tiempo_actual - tiempo_inicio) / 1000  # segundos
        # Calcular spawn cooldown para bats
        spawn_cooldown = max(spawn_minimo, spawn_cooldown_bat_base - int(tiempo_transcurrido * 10))
        # Calcular spawn cooldown para meteoritos
        spawn_cooldown_meteorito = max(
            spawn_minimo_meteorito,
            spawn_cooldown_meteorito_base - int(tiempo_transcurrido * 12)
        )
        # velocidad de los enemigos
        vel_max_actual = min(vel_max_limite, vel_max + tiempo_transcurrido * 0.05)

        # Calcular tiempo jugando
        tiempo_actual = pygame.time.get_ticks()
        tiempo_jugando = (tiempo_actual - tiempo_inicio) // 1000
        minutos = tiempo_jugando // 60
        segundos = tiempo_jugando % 60
        tiempo_texto = f"Tiempo: {minutos:02}:{segundos:02}"
        #================Controles del jugador================
        keys = pygame.key.get_pressed()
        if not dash_activo:
            if keys[pygame.K_a]:
                jugador_rect.x -= x_velocidad
                mirando_derecha = False
                moviendo = True
            if keys[pygame.K_d]:
                jugador_rect.x += x_velocidad
                mirando_derecha = True
                moviendo = True
            if keys[pygame.K_s] and saltando:
                y_velocidad += 1.3
                caida_rapida = True
        #================Física del jugador================
        # Gravedad
        if saltando:
            y_velocidad += gravedad
            jugador_rect.y += y_velocidad
        # Colisión con el suelo
        if jugador_rect.y >= alto - alto_piso - jugador_rect.height + tope_piso:
            jugador_rect.y = alto - alto_piso - jugador_rect.height + tope_piso
            saltando = False
            caida_rapida = False
            doble_Salto = False
        # Dash
        if dash_activo:
            if mirando_derecha:
                jugador_rect.x += dash_velocidad
            else:
                jugador_rect.x -= dash_velocidad
            dash_frame += 0.3 
            if dash_frame >= len(dash_frames):
                dash_frame = 0
            if pygame.time.get_ticks() - dash_tiempo > dash_duracion:
                dash_activo = False
        #================CONTROL DE FRAMES================
        # Animación de correr
        if moviendo:
            frame_actual += 0.4
            if frame_actual >= len(correr_frames):
                frame_actual = 0
        else:
            frame_actual = 0
        # Animación de salto
        if saltando:
            frame_SC += 0.3
            if frame_SC >= len(salto_frames):
                frame_SC = 0
        # Animación de daño
        if daño_activo:
            daño_frame += 0.4
            if daño_frame >= len(damage):
                daño_frame = 0
            if pygame.time.get_ticks() - daño_tiempo > daño_duracion:
                daño_activo = False
        #================LOGICA DE ENEMIGOS================
        #================Muercielagos================
        for bat in bats:
            hitbox = bat["rect"].inflate(-120, -120)
            # Movimiento
            if bat["vivo"]:
                bat["rect"].x += bat["vel"] * bat["dir"]
                bat["fly_frame"] += 0.25
                if bat["fly_frame"] >= len(bat_fly):
                    bat["fly_frame"] = 0
                hitbox = bat["rect"].inflate(-120, -120)
                if hitbox.colliderect(jugador_rect) and not bat["atacando"]:
                    bat["attack_delay"] = pygame.time.get_ticks()
                    bat["attack_wait"] = random.randint(50, 120)
                    bat["atacando"] = "preparando"
            # Ataque
            if bat["atacando"] == "preparando":
                if not hitbox.colliderect(jugador_rect):
                    bat["atacando"] = False  
                elif pygame.time.get_ticks() - bat["attack_delay"] > bat["attack_wait"]:
                    bat["atacando"] = True
                    bat["attack_frame"] = 0
                    bat["hit_aplicado"] = False
            elif bat["atacando"] == True:
                if not hitbox.colliderect(jugador_rect):
                    bat["atacando"] = False 
                bat["attack_frame"] += 0.3
            # Daño
                if int(bat["attack_frame"]) == 3 and not bat["hit_aplicado"]:
                    tiempo_actual = pygame.time.get_ticks()
                    if tiempo_actual - ultimo_daño > cooldown_daño:
                        daño_activo = True
                        daño_tiempo = tiempo_actual
                        ultimo_daño = tiempo_actual
                        daño_frame = 0
                        vida -= 1
                        mostrar_golpe = True
                        tiempo_golpe = pygame.time.get_ticks()
                    bat["hit_aplicado"] = True
            # Fin del ataque
                if bat["attack_frame"] >= len(bat_attack):
                    bat["atacando"] = False
        #================Meteoritos================
        for m in meteoritos[:]:
            m["rect"].y += m["vel"]
            m["frame"] += m["frame_speed"]
        # Animación
            if m["frame"] >= len(meteorito):
                m["frame"] = 0
        # Colisión
            hitbox_m = m["rect"].inflate(-80, -80)
            if hitbox_m.colliderect(jugador_rect):
                tiempo_actual = pygame.time.get_ticks()
                if tiempo_actual - ultimo_daño > cooldown_daño:
                    daño_activo = True
                    daño_tiempo = tiempo_actual
                    ultimo_daño = tiempo_actual
                    daño_frame = 0
                    vida -= 1
                    mostrar_golpe = True
                    tiempo_golpe = pygame.time.get_ticks()
                meteoritos.remove(m)
                continue
        # Eliminar meteoritos que salgan de pantalla
            if m["rect"].top > alto:
                meteoritos.remove(m)

    #================LOGICA DE MORIR================
    if vida <= 0 and estado_personaje == "VIVO":
        estado_juego = "MUERTO"
        estado_personaje = "MUERTO" 
        frame_muerte = 0
        tiempo_muerte = pygame.time.get_ticks()
        bats.clear()
        meteoritos.clear()

    #================SECCION DE DIBUJO================
    #Dibujar fondo
    pantalla.blit(fondo, (0, 0))
    #Dibujar piso
    pantalla.blit(piso, (0, alto - alto_piso))
    #Dibujar meteoritos
    for m in meteoritos:
        frame_meteorito = meteorito[int(m["frame"])]
        pantalla.blit(frame_meteorito, m["rect"])
    #Dibujar perfil y tiempo
    pantalla.blit(perfil_surface, (20, 20))
    texto_surface = fuente_tiempo.render(tiempo_texto, True, (29, 47, 46))
    pantalla.blit(texto_surface, (20, alto - 98))
    #Dibujar mensaje de estado
    if estado_juego == "MUERTO":
        mensaje = fuente_tiempo.render("Moriste", True, (173, 47, 69))
    elif estado_juego == "PAUSE":
        mensaje = fuente_tiempo.render("Pausa", True, (200, 200, 0))
    elif estado_juego == "JUGANDO":
        if mostrar_golpe:
            mensaje = fuente_tiempo.render("¡Chocaste!", True, (173, 47, 69))
        else:
            mensaje = fuente_tiempo.render("Jugando", True, (114, 188, 172))
    else:
        mensaje = fuente_tiempo.render("", True, (0, 0, 0))
    pantalla.blit(mensaje, (ancho // 2 - 100, 50))
    #Dibujar Muercielagos
    for bat in bats:
        if bat["vivo"]:
            bat["vel"] += 0.001
            bat["vel"] = min(bat["vel"], vel_max_limite)
            if bat["dir"] == -1:
                if bat["atacando"] == True:
                    imagen_bat = bat_attack[int(bat["attack_frame"])]
                elif bat["atacando"] == "preparando": 
                    imagen_bat = bat_fly[int(bat["fly_frame"])]
                else:
                    imagen_bat = bat_fly[int(bat["fly_frame"])]
            else:
                if bat["atacando"] == True:
                    imagen_bat = bat_attack_izq[int(bat["attack_frame"])]
                elif bat["atacando"] == "preparando":
                    imagen_bat = bat_fly_izq[int(bat["fly_frame"])]
                else:
                    imagen_bat = bat_fly_izq[int(bat["fly_frame"])]
            pantalla.blit(imagen_bat, bat["rect"])
    #================Dibujar personaje================
    # Dibujar muerte
    if estado_personaje == "MUERTO":
        if estado_juego == "MUERTO":
            if frame_muerte < len(muerte) - 1:
                frame_muerte += 0.2
        if frame_muerte >= len(muerte):
            frame_muerte = len(muerte) - 1
        imagen = muerte[int(frame_muerte)] if mirando_derecha else muerte_izq[int(frame_muerte)]
    # Dibujar daño
    elif daño_activo:
        if mirando_derecha:
            imagen = damage[int(daño_frame)]
        else:
            imagen = damage_izq[int(daño_frame)]
    # Dibujar dash
    elif dash_activo:
        if mirando_derecha:
            imagen = dash_frames[int(dash_frame)] 
        else:
            imagen = dash_izq_frames[int(dash_frame)]  
    # Dibujar caida rapida
    elif caida_rapida and saltando:
        imagen = caida_rapida_escalar if mirando_derecha else caida_rapida_izq  
    # Dibujar salto
    elif saltando:
        if y_velocidad < 0:
            imagen = salto_frames[int(frame_SC)] if mirando_derecha else salto_izq_frames[int(frame_SC)]
        else:
            imagen = caida_frames[int(frame_SC)] if mirando_derecha else caida_izq_frames[int(frame_SC)]
    # Dibujar movimiento
    elif moviendo:
        if mirando_derecha:
            imagen = correr_frames[int(frame_actual)]
        else:
            imagen = correr_izq[int(frame_actual)]
    # Dibujar personaje quieto
    else:
        imagen = personaje if mirando_derecha else personaje_izq
    pantalla.blit(imagen, jugador_rect)

    #================Dibujar vida================
    for i in range(3):
        if i < vida:
            pantalla.blit(vida_llena_surface, (30 + i * 45, 180))
        else:
            pantalla.blit(vida_vacia_surface, (30 + i * 45, 180))
    
    #================Dibujar menu================
    if estado_juego == "MENU":
        play_rect.center = (ancho // 2 - 200, alto // 2)
        exit_rect.center = (ancho // 2 + 200, alto // 2)
        options_rect.center = (ancho // 2, alto // 2)
        fondo_borroso = blur_surface(pantalla.copy())
        pantalla.blit(fondo_borroso, (0, 0))
        pantalla.blit(play_surface, play_rect)
        pantalla.blit(exit_surface, exit_rect)
        pantalla.blit(options_surface, options_rect)
    
    #================Dibujar pause================
    if estado_juego == "PAUSE":
        play_rect.center = (ancho // 2 - 270, alto // 2)
        exit_rect.center = (ancho // 2 + 270, alto // 2)
        restart_rect.center = (ancho // 2 + 90, alto // 2)
        options_rect.center = (ancho // 2 - 90, alto // 2)
        fondo_borroso = blur_surface(pantalla.copy())
        pantalla.blit(fondo_borroso, (0, 0))
        pantalla.blit(play_surface, play_rect)
        pantalla.blit(exit_surface, exit_rect)
        pantalla.blit(restart_surface, restart_rect)
        pantalla.blit(options_surface, options_rect)
    
    #================Dibujar opciones de dificultad================
    if estado_juego == "OPTIONS":
        facil_rect.center = (ancho // 2 - 200, alto // 2 - 40)
        normal_rect.center = (ancho // 2, alto // 2 - 40)
        dificil_rect.center = (ancho // 2 + 200, alto // 2 - 40)
        fondo_borroso = blur_surface(pantalla.copy())
        pantalla.blit(fondo_borroso, (0, 0))
        pantalla.blit(dificultad_surface, (ancho // 2 -170, alto // 2 - 300))
        if dificultad == "FACIL":
            pantalla.blit(oscurecer_surface(facil_surface), facil_rect)
        else:
            pantalla.blit(facil_surface, facil_rect)
        if dificultad == "NORMAL":
            pantalla.blit(oscurecer_surface(normal_surface), normal_rect)
        else:
            pantalla.blit(normal_surface, normal_rect)
        if dificultad == "DIFICIL":
            pantalla.blit(oscurecer_surface(dificil_surface), dificil_rect)
        else:
            pantalla.blit(dificil_surface, dificil_rect)
    
    #================Dibujar pause en juego================
    if estado_juego in ["JUGANDO", "MUERTO"]:
        pantalla.blit(pause_surface, pause_rect)
    
    #================Dibujar puntero================
    x_mouse, y_mouse = pygame.mouse.get_pos()
    pantalla.blit(puntero_surface, (x_mouse - 25, y_mouse - 25))

    #================Filtrar bats vivos================
    bats = [bat for bat in bats if bat["vivo"]]
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()