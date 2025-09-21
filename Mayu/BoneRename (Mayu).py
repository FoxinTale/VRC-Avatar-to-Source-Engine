import bpy

# Define a dictionary of bone name replacements
bone_replacements = {
    "Hips": "ValveBiped.Bip01_Pelvis",
    "Spine": "ValveBiped.Bip01_Spine",
    "Chest": "ValveBiped.Bip01_Spine4",
    "Neck": "ValveBiped.Bip01_Neck1",
    "Head": "ValveBiped.Bip01_Head1",
    
    "Shoulder_L": "ValveBiped.Bip01_L_Clavicle",
    "Upper Arm_L": "ValveBiped.Bip01_L_UpperArm",
    "Lower Arm_L": "ValveBiped.Bip01_L_Forearm",
    "Hand_L": "ValveBiped.Bip01_L_Hand",
    "Thumb Proximal_L": "ValveBiped.Bip01_L_Finger0",
    "Thumb Intermediate_L": "ValveBiped.Bip01_L_Finger01",
    "Thumb Distal_L": "ValveBiped.Bip01_L_Finger02",
    "Index Proximal_L": "ValveBiped.Bip01_L_Finger1",
    "Index Intermediate_L": "ValveBiped.Bip01_L_Finger11",
    "Index Distal_L": "ValveBiped.Bip01_L_Finger12",
    "Middle Proximal_L": "ValveBiped.Bip01_L_Finger2",
    "Middle Intermediate_L": "ValveBiped.Bip01_L_Finger21",
    "Middle Distal_L": "ValveBiped.Bip01_L_Finger22",
    "Ring Proximal_L": "ValveBiped.Bip01_L_Finger3",
    "Ring Intermediate_L": "ValveBiped.Bip01_L_Finger31",
    "Ring Distal_L": "ValveBiped.Bip01_L_Finger32",
    "Little Proximal_L": "ValveBiped.Bip01_L_Finger4",
    "Little Intermediate_L": "ValveBiped.Bip01_L_Finger41",
    "Little Distal_L": "ValveBiped.Bip01_L_Finger42",
    
    "Shoulder_R": "ValveBiped.Bip01_R_Clavicle",
    "Upper Arm_R": "ValveBiped.Bip01_R_UpperArm",
    "Lower Arm_R": "ValveBiped.Bip01_R_Forearm",
    "Hand_R": "ValveBiped.Bip01_R_Hand",
    "Thumb Proximal_R": "ValveBiped.Bip01_R_Finger0",
    "Thumb Intermediate_R": "ValveBiped.Bip01_R_Finger01",
    "Thumb Distal_R": "ValveBiped.Bip01_R_Finger02",
    "Index Proximal_R": "ValveBiped.Bip01_R_Finger1",
    "Index Intermediate_R": "ValveBiped.Bip01_R_Finger11",
    "Index Distal_R": "ValveBiped.Bip01_R_Finger12",
    "Middle Proximal_R": "ValveBiped.Bip01_R_Finger2",
    "Middle Intermediate_R": "ValveBiped.Bip01_R_Finger21",
    "Middle Distal_R": "ValveBiped.Bip01_R_Finger22",
    "Ring Proximal_R": "ValveBiped.Bip01_R_Finger3",
    "Ring Intermediate_R": "ValveBiped.Bip01_R_Finger31",
    "Ring Distal_R": "ValveBiped.Bip01_R_Finger32",
    "Little Proximal_R": "ValveBiped.Bip01_R_Finger4",
    "Little Intermediate_R": "ValveBiped.Bip01_R_Finger41",
    "Little Distal_R": "ValveBiped.Bip01_R_Finger42",
    
    "Upper Leg_L": "ValveBiped.Bip01_L_Thigh",
    "Lower Leg_L": "ValveBiped.Bip01_L_Calf",
    "Foot_L": "ValveBiped.Bip01_L_Foot",
    "Toe_L": "ValveBiped.Bip01_L_Toe0",
    
    "Upper Leg_R": "ValveBiped.Bip01_R_Thigh",
    "Lower Leg_R": "ValveBiped.Bip01_R_Calf",
    "Foot_R": "ValveBiped.Bip01_R_Foot",
    "Toe_R": "ValveBiped.Bip01_R_Toe0"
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