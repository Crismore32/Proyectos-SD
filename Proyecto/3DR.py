import numpy as np

def rot_x(theta):
    return np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])

def rot_y(theta):
    return np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])

def rot_z(theta):
    return np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])

# Vector inicial
v = np.array([1, 0, 0])

# Ángulo en radianes
theta = np.radians(90)

# ROTACIONES
v_rx = rot_x(theta) @ v
v_ry = rot_y(theta) @ v
v_rz = rot_z(theta) @ v

print("Vector original:", v)
print("Rotado sobre X:", v_rx)
print("Rotado sobre Y:", v_ry)
print("Rotado sobre Z:", v_rz)

