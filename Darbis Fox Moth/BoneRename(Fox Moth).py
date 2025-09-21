import bpy

# Define a dictionary of bone name replacements
bone_replacements = {
    "Hips": "ValveBiped.Bip01_Pelvis",
    "Spine": "ValveBiped.Bip01_Spine",
    "Chest": "ValveBiped.Bip01_Spine4",
    "Neck": "ValveBiped.Bip01_Neck1",
    "Head": "ValveBiped.Bip01_Head1",
    
    "Shoulder.L": "ValveBiped.Bip01_L_Clavicle",
    "UpperArm.L": "ValveBiped.Bip01_L_UpperArm",
    "LowerArm.L": "ValveBiped.Bip01_L_Forearm",
    "Hand.L": "ValveBiped.Bip01_L_Hand",
    "Thumb.L.001": "ValveBiped.Bip01_L_Finger0",
    "Thumb.L.002": "ValveBiped.Bip01_L_Finger01",
    "Thumb.L.003": "ValveBiped.Bip01_L_Finger02",
    "IndexF.L.001": "ValveBiped.Bip01_L_Finger1",
    "IndexF.L.002": "ValveBiped.Bip01_L_Finger11",
    "IndexF.L.003": "ValveBiped.Bip01_L_Finger12",
    "MiddleF.L.001": "ValveBiped.Bip01_L_Finger2",
    "MiddleF.L.002": "ValveBiped.Bip01_L_Finger21",
    "MiddleF.L.003": "ValveBiped.Bip01_L_Finger22",
    "RingF.L.001": "ValveBiped.Bip01_L_Finger3",
    "RingF.L.002": "ValveBiped.Bip01_L_Finger31",
    "RingF.L.003": "ValveBiped.Bip01_L_Finger32",
    "LittleF.L.001": "ValveBiped.Bip01_L_Finger4",
    "LittleF.L.002": "ValveBiped.Bip01_L_Finger41",
    "LittleF.L.003": "ValveBiped.Bip01_L_Finger42",
    
    "Shoulder.R": "ValveBiped.Bip01_R_Clavicle",
    "UpperArm.R": "ValveBiped.Bip01_R_UpperArm",
    "LowerArm.R": "ValveBiped.Bip01_R_Forearm",
    "Hand.R": "ValveBiped.Bip01_R_Hand",
    "Thumb.R.001": "ValveBiped.Bip01_R_Finger0",
    "Thumb.R.002": "ValveBiped.Bip01_R_Finger01",
    "Thumb.R.003": "ValveBiped.Bip01_R_Finger02",
    "IndexF.R.001": "ValveBiped.Bip01_R_Finger1",
    "IndexF.R.002": "ValveBiped.Bip01_R_Finger11",
    "IndexF.R.003": "ValveBiped.Bip01_R_Finger12",
    "MiddleF.R.001": "ValveBiped.Bip01_R_Finger2",
    "MiddleF.R.002": "ValveBiped.Bip01_R_Finger21",
    "MiddleF.R.003": "ValveBiped.Bip01_R_Finger22",
    "RingF.R.001": "ValveBiped.Bip01_R_Finger3",
    "RingF.R.002": "ValveBiped.Bip01_R_Finger31",
    "RingF.R.003": "ValveBiped.Bip01_R_Finger32",
    "LittleF.R.001": "ValveBiped.Bip01_R_Finger4",
    "LittleF.R.002": "ValveBiped.Bip01_R_Finger41",
    "LittleF.R.003": "ValveBiped.Bip01_R_Finger42",
    
    "UpperLeg.L": "ValveBiped.Bip01_L_Thigh",
    "LowerLeg.L": "ValveBiped.Bip01_L_Calf",
    "Foot.L": "ValveBiped.Bip01_L_Foot",
    "ToeRoot.L": "ValveBiped.Bip01_L_Toe0",
    
    "UpperLeg.R": "ValveBiped.Bip01_R_Thigh",
    "LowerLeg.R": "ValveBiped.Bip01_R_Calf",
    "Foot.R": "ValveBiped.Bip01_R_Foot",
    "ToeRoot.R": "ValveBiped.Bip01_R_Toe0"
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