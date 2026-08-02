designFile = "D:/altium/xedoline/PDNAnalyzer_Output/doline1/odb.tgz"

powerNets = ["3.3V"]

groundNets = ["GND"]

excitation = [
{
"id": "0",
"type": "source",
"power_pins": [ ("AMS1", "2"), ("AMS1", "4") ],
"ground_pins": [ ("AMS1", "1") ],
"voltage": 3.3,
"Rpin": 0,
}
,
{
"id": "1",
"type": "load",
"power_pins": [ ("U1", "64"), ("U1", "48"), ("U1", "32"), ("U1", "19"), ("U1", "13"), ("U1", "1") ],
"ground_pins": [ ("U1", "63"), ("U1", "47"), ("U1", "31"), ("U1", "18"), ("U1", "12") ],
"current": 0.5,
"Rpin": 1.09090909090909,
}
]


voltage_regulators = []


# Resistors / Inductors

passives = []


# Material Properties:

tech = [

        {'name': 'TOP_SOLDER', 'DielectricConstant': 3.5, 'Thickness': 1.016E-05},
        {'name': 'TOP_LAYER', 'Conductivity': 47000000, 'Thickness': 3.556E-05},
        {'name': 'SUBSTRATE-1', 'DielectricConstant': 4.8, 'Thickness': 0.00032004},
        {'name': 'BOTTOM_LAYER', 'Conductivity': 47000000, 'Thickness': 3.556E-05},
        {'name': 'BOTTOM_SOLDER', 'DielectricConstant': 3.5, 'Thickness': 1.016E-05}

       ]

special_settings = {'removecutoutsize' : 7.8 }


plating_thickness = 0.7
finished_hole_diameters = False
