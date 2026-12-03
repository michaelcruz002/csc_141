# Optional tool: See which buttons and axes your controller uses.
import pygame

pygame.init()
pygame.joystick.init()
pygame.display.set_mode((420, 170))
pygame.display.set_caption('Game Controller Test - close to quit')
print('Connect your controller, then press buttons or move the sticks.')

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.JOYDEVICEADDED:
            pad = pygame.joystick.Joystick(event.device_index)
            print('Connected:', pad.get_name())
        elif event.type == pygame.JOYBUTTONDOWN:
            print('Button:', event.button)
        elif event.type == pygame.JOYAXISMOTION and abs(event.value) > 0.4:
            print('Axis:', event.axis, 'Value:', round(event.value, 2))
        elif event.type == pygame.JOYHATMOTION:
            print('D-pad:', event.value)

pygame.quit()
