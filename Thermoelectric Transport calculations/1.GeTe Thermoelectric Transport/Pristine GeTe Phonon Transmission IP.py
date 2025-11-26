# %% opt_device_conf_1 (35)

# -------------------------------------------------------------
# Left Electrode
# -------------------------------------------------------------

# Set up lattice
vector_a = [3.9500000000000006, 0.0, 0.0]*Angstrom
vector_b = [0.0, 20.0, 0.0]*Angstrom
vector_c = [0.0, 0.0, 6.841600689897]*Angstrom
left_electrode_lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
left_electrode_elements = [Tellurium, Germanium, Tellurium, Germanium]

# Define coordinates
left_electrode_coordinates = [[  2.963527034724,  10.803369153451,   0.569935702522],
                              [  2.963473254649,   9.196630846549,   2.850864642426],
                              [  0.988527034724,  10.803369153451,   3.990736047471],
                              [  0.988473254649,   9.196630846549,   6.271664987375]]*Angstrom

# Set up configuration
left_electrode = BulkConfiguration(
    bravais_lattice=left_electrode_lattice,
    elements=left_electrode_elements,
    cartesian_coordinates=left_electrode_coordinates
    )

# -------------------------------------------------------------
# Right Electrode
# -------------------------------------------------------------

# Set up lattice
vector_a = [3.9500000000000006, 0.0, 0.0]*Angstrom
vector_b = [0.0, 20.0, 0.0]*Angstrom
vector_c = [0.0, 0.0, 6.841600689897]*Angstrom
right_electrode_lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
right_electrode_elements = [Tellurium, Germanium, Tellurium, Germanium]

# Define coordinates
right_electrode_coordinates = [[  2.991186534059,  10.75114510298 ,   0.569935702522],
                               [  2.991132753984,   9.144406796078,   2.850864642426],
                               [  1.016186534059,  10.75114510298 ,   3.990736047471],
                               [  1.016132753984,   9.144406796078,   6.271664987375]]*Angstrom

# Set up configuration
right_electrode = BulkConfiguration(
    bravais_lattice=right_electrode_lattice,
    elements=right_electrode_elements,
    cartesian_coordinates=right_electrode_coordinates
    )

# -------------------------------------------------------------
# Central Region
# -------------------------------------------------------------

# Set up lattice
vector_a = [11.850000000000001, 0.0, 0.0]*Angstrom
vector_b = [0.0, 20.0, 0.0]*Angstrom
vector_c = [0.0, 0.0, 27.337632889702338]*Angstrom
central_region_lattice = UnitCell(vector_a, vector_b, vector_c)

# Define elements
central_region_elements = [Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium,
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Tellurium, Tellurium, Germanium, Germanium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium,
                           Tellurium, Germanium, Tellurium, Germanium, Tellurium, Germanium]

# Define coordinates
central_region_coordinates = [[  2.963527034724,  10.803369153451,   0.569935702522],
                              [  2.963473254649,   9.196630846549,   2.850864642426],
                              [  0.988527034724,  10.803369153451,   3.990736047471],
                              [  0.988473254649,   9.196630846549,   6.271664987375],
                              [  6.913527034724,  10.803369153451,   0.569935702522],
                              [  6.913473254649,   9.196630846549,   2.850864642426],
                              [  4.938527034724,  10.803369153451,   3.990736047471],
                              [  4.938473254649,   9.196630846549,   6.271664987375],
                              [ 10.863527034724,  10.803369153451,   0.569935702522],
                              [ 10.863473254649,   9.196630846549,   2.850864642426],
                              [  8.888527034724,  10.803369153451,   3.990736047471],
                              [  8.888473254649,   9.196630846549,   6.271664987375],
                              [  2.96348148431 ,  10.76202390554 ,   7.405316888416],
                              [  6.91348148431 ,  10.76202390554 ,   7.405316888416],
                              [ 10.86348148431 ,  10.76202390554 ,   7.405316888416],
                              [  6.896832021449,   9.157408005246,   9.693334054042],
                              [  2.945788164574,   9.159061680114,   9.694551370808],
                              [ 10.849711659305,   9.158657164396,   9.694275418858],
                              [  4.921849054753,  10.772156862708,  10.829438470282],
                              [  0.972221924956,  10.775624721494,  10.830460643057],
                              [  8.872150589467,  10.769094134083,  10.829940022086],
                              [  1.007874694663,   9.169879279862,  13.115119122849],
                              [  8.903907528388,   9.16733103288 ,  13.115866972829],
                              [  4.954614859677,   9.169283142824,  13.11691726267 ],
                              [  6.931192445814,  10.77903895642 ,  14.257313108196],
                              [ 10.880962813887,  10.774819002846,  14.257756965638],
                              [  2.981658414884,  10.780783322761,  14.257954248867],
                              [  6.899350693418,   9.181592352194,  16.548151928937],
                              [  2.94831412709 ,   9.181936369719,  16.54777321532 ],
                              [ 10.848245687483,   9.181225279465,  16.55005189278 ],
                              [  0.973630838945,  10.803130202909,  17.669287858714],
                              [  8.874021595419,  10.805101415237,  17.668775993783],
                              [  4.923779833938,  10.802376959754,  17.669111387137],
                              [  1.016179689409,   9.188343293245,  19.937464221746],
                              [  4.966179689409,   9.188343293245,  19.937464221746],
                              [  8.916179689409,   9.188343293245,  19.937464221746],
                              [  2.991186534059,  10.75114510298 ,  21.065967902327],
                              [  2.991132753984,   9.144406796078,  23.346896842231],
                              [  1.016186534059,  10.75114510298 ,  24.486768247276],
                              [  1.016132753984,   9.144406796078,  26.76769718718 ],
                              [  6.941186534059,  10.75114510298 ,  21.065967902327],
                              [  6.941132753984,   9.144406796078,  23.346896842231],
                              [  4.966186534059,  10.75114510298 ,  24.486768247276],
                              [  4.966132753984,   9.144406796078,  26.76769718718 ],
                              [ 10.891186534059,  10.75114510298 ,  21.065967902327],
                              [ 10.891132753984,   9.144406796078,  23.346896842231],
                              [  8.916186534059,  10.75114510298 ,  24.486768247276],
                              [  8.916132753984,   9.144406796078,  26.76769718718 ]]*Angstrom

# Set up configuration
central_region = BulkConfiguration(
    bravais_lattice=central_region_lattice,
    elements=central_region_elements,
    cartesian_coordinates=central_region_coordinates
    )

opt_device_conf_1_35 = DeviceConfiguration(
    central_region,
    [left_electrode, right_electrode],
    equivalent_electrode_lengths=[6.841600689897, 6.841600689897]*Angstrom,
    transverse_electrode_repetitions=[[3, 1], [3, 1]],
    )
opt_device_conf_1_35_name = "opt_device_conf_1_35"

nlsave('AmGT48NPn.hdf5', opt_device_conf_1_35)


# %% Set ForceFieldCalculator

# %% ForceFieldCalculator

potentialSet = QuantumATK_MTP_GST_2022_12()
calculator = TremoloXCalculator(parameters=potentialSet)


nlsave('AmGT48NPn.hdf5', calculator)


# %% Set Calculator

opt_device_conf_1_35.setCalculator(calculator)

opt_device_conf_1_35.update()

nlsave('AmGT48NPn.hdf5', opt_device_conf_1_35)


# %% DynamicalMatrix

dynamical_matrix = DynamicalMatrix(
    configuration=opt_device_conf_1_35,
    filename='AmGT48NPn.hdf5',
    object_id='dm',
    calculator=calculator
)
dynamical_matrix.update()


# %% PhononTransmissionSpectrum

phonon_transmission_spectrum = PhononTransmissionSpectrum(
    dynamical_matrix=dynamical_matrix,
    configuration=opt_device_conf_1_35
)
nlsave('AmGT48NPn.hdf5', phonon_transmission_spectrum)
