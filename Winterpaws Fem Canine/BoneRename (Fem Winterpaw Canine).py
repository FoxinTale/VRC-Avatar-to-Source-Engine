import bpy

# Define a dictionary of bone name replacements
bone_replacements = {
    "Hips": "ValveBiped.Bip01_Pelvis",
    "Spine": "ValveBiped.Bip01_Spine",
    "Chest": "ValveBiped.Bip01_Spine4",
    "Neck": "ValveBiped.Bip01_Neck1",
    "Head": "ValveBiped.Bip01_Head1",
    
    "shoulder.L": "ValveBiped.Bip01_L_Clavicle",
    "upper_arm.L": "ValveBiped.Bip01_L_UpperArm",
    "forearm.L": "ValveBiped.Bip01_L_Forearm",
    "hand.L": "ValveBiped.Bip01_L_Hand",
    "thumb.01.L": "ValveBiped.Bip01_L_Finger0",
    "thumb.02.L": "ValveBiped.Bip01_L_Finger01",
    "thumb.03.L": "ValveBiped.Bip01_L_Finger02",
    "f_index.01.L": "ValveBiped.Bip01_L_Finger1",
    "f_index.02.L": "ValveBiped.Bip01_L_Finger11",
    "f_index.03.L": "ValveBiped.Bip01_L_Finger12",
    "f_middle.01.L": "ValveBiped.Bip01_L_Finger2",
    "f_middle.02.L": "ValveBiped.Bip01_L_Finger21",
    "f_middle.03.L": "ValveBiped.Bip01_L_Finger22",
    "f_ring.01.L": "ValveBiped.Bip01_L_Finger3",
    "f_ring.02.L": "ValveBiped.Bip01_L_Finger31",
    "f_ring.03.L": "ValveBiped.Bip01_L_Finger32",
    "f_pinky.01.L": "ValveBiped.Bip01_L_Finger4",
    "f_pinky.02.L": "ValveBiped.Bip01_L_Finger41",
    "f_pinky.03.L": "ValveBiped.Bip01_L_Finger42",
    
    "shoulder.R": "ValveBiped.Bip01_R_Clavicle",
    "upper_arm.R": "ValveBiped.Bip01_R_UpperArm",
    "forearm.R": "ValveBiped.Bip01_R_Forearm",
    "hand.R": "ValveBiped.Bip01_R_Hand",
    "thumb.01.R": "ValveBiped.Bip01_R_Finger0",
    "thumb.02.R": "ValveBiped.Bip01_R_Finger01",
    "thumb.03.R": "ValveBiped.Bip01_R_Finger02",
    "f_index.01.R": "ValveBiped.Bip01_R_Finger1",
    "f_index.02.R": "ValveBiped.Bip01_R_Finger11",
    "f_index.03.R": "ValveBiped.Bip01_R_Finger12",
    "f_middle.01.R": "ValveBiped.Bip01_R_Finger2",
    "f_middle.02.R": "ValveBiped.Bip01_R_Finger21",
    "f_middle.03.R": "ValveBiped.Bip01_R_Finger22",
    "f_ring.01.R": "ValveBiped.Bip01_R_Finger3",
    "f_ring.02.R": "ValveBiped.Bip01_R_Finger31",
    "f_ring.03.R": "ValveBiped.Bip01_R_Finger32",
    "f_pinky.01.R": "ValveBiped.Bip01_R_Finger4",
    "f_pinky.02.R": "ValveBiped.Bip01_R_Finger41",
    "f_pinky.03.R": "ValveBiped.Bip01_R_Finger42",
    
    "Left leg": "ValveBiped.Bip01_L_Thigh",
    "shin.L": "ValveBiped.Bip01_L_Calf",
    "foot.L": "ValveBiped.Bip01_L_Foot",
    "toe.L": "ValveBiped.Bip01_L_Toe0",
    
    "Right leg": "ValveBiped.Bip01_R_Thigh",
    "shin.R": "ValveBiped.Bip01_R_Calf",
    "foot.R": "ValveBiped.Bip01_R_Foot",
    "toe.R": "ValveBiped.Bip01_R_Toe0"
}

# Loop through all the meshes in the scene
for mesh in bpy.data.meshes:
    # Check if the mesh has shape keys
    if mesh.shape_keys:
        # Loop through all the shape keys in the mesh
        for shape_key in mesh.shape_keys.key_blocks:
            # Replace all underscores in the shape key's name with spaces
            shape_key.name = shape_key.name.replace('_', '')

# Loop through all the armatures in the scene
for armature in bpy.data.armatures:
    # Loop through all the bones in the armature
    for bone in armature.bones:
        # Check if the bone name is in the dictionary of replacements
        if bone.name in bone_replacements and bone_replacements[bone.name] != "none":
            # Rename the bone
            bone.name = bone_replacements[bone.name]

print("Bones and shape keys have been renamed successfully!")



# 