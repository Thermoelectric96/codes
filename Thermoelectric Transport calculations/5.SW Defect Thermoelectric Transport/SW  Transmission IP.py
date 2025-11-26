# %% DeviceConfiguration_0 (7)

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
left_electrode_coordinates = [[  2.963525703445,  10.803369153451,   0.582685335588],
                              [  2.96347192337 ,   9.196630846549,   2.863614275492],
                              [  0.988525703445,  10.803369153451,   4.003485680537],
                              [  0.98847192337 ,   9.196630846549,   6.284414620441]]*Angstrom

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
right_electrode_coordinates = [[  2.963525703445,  10.803369153451,   0.582685335588],
                               [  2.96347192337 ,   9.196630846549,   2.863614275492],
                               [  0.988525703445,  10.803369153451,   4.003485680537],
                               [  0.98847192337 ,   9.196630846549,   6.284414620441]]*Angstrom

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
vector_c = [0.0, 0.0, 27.366402759588198]*Angstrom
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
central_region_coordinates = [[  2.963525703445,  10.803369153451,   0.582685335588],
                              [  2.96347192337 ,   9.196630846549,   2.863614275492],
                              [  0.988525703445,  10.803369153451,   4.003485680537],
                              [  0.98847192337 ,   9.196630846549,   6.284414620441],
                              [  6.913525703445,  10.803369153451,   0.582685335588],
                              [  6.91347192337 ,   9.196630846549,   2.863614275492],
                              [  4.938525703445,  10.803369153451,   4.003485680537],
                              [  4.93847192337 ,   9.196630846549,   6.284414620441],
                              [ 10.863525703445,  10.803369153451,   0.582685335588],
                              [ 10.86347192337 ,   9.196630846549,   2.863614275492],
                              [  8.888525703445,  10.803369153451,   4.003485680537],
                              [  8.88847192337 ,   9.196630846549,   6.284414620441],
                              [  2.963525703445,  10.803369153451,   7.424286025485],
                              [  6.913525703445,  10.803369153451,   7.424286025485],
                              [ 10.863525703445,  10.803369153451,   7.424286025485],
                              [  2.96347192337 ,   9.196630846549,   9.705214965389],
                              [  6.91347192337 ,   9.196630846549,   9.705214965389],
                              [ 10.86347192337 ,   9.196630846549,   9.705214965389],
                              [  0.988525703445,  10.803369153451,  10.845086370434],
                              [  4.938525703445,  10.803369153451,  10.845086370434],
                              [  8.888525703445,  10.803369153451,  10.845086370434],
                              [  0.98847192337 ,   9.196630846549,  13.126015310338],
                              [  6.469080533752,   9.265409369009,  12.678907455657],
                              [  8.88847192337 ,   9.196630846549,  13.126015310338],
                              [  2.963525703445,  10.803369153451,  14.265886715382],
                              [  5.455697981283,  10.706294333894,  14.583036407974],
                              [ 10.863525703445,  10.803369153451,  14.265886715382],
                              [  2.96347192337 ,   9.196630846549,  16.546815655286],
                              [  6.91347192337 ,   9.196630846549,  16.546815655286],
                              [ 10.86347192337 ,   9.196630846549,  16.546815655286],
                              [  0.988525703445,  10.803369153451,  17.686687060331],
                              [  4.938525703445,  10.803369153451,  17.686687060331],
                              [  8.888525703445,  10.803369153451,  17.686687060331],
                              [  0.98847192337 ,   9.196630846549,  19.967616000235],
                              [  4.93847192337 ,   9.196630846549,  19.967616000235],
                              [  8.88847192337 ,   9.196630846549,  19.967616000235],
                              [  2.963525703445,  10.803369153451,  21.107487405279],
                              [  2.96347192337 ,   9.196630846549,  23.388416345183],
                              [  0.988525703445,  10.803369153451,  24.528287750228],
                              [  0.98847192337 ,   9.196630846549,  26.809216690132],
                              [  6.913525703445,  10.803369153451,  21.107487405279],
                              [  6.91347192337 ,   9.196630846549,  23.388416345183],
                              [  4.938525703445,  10.803369153451,  24.528287750228],
                              [  4.93847192337 ,   9.196630846549,  26.809216690132],
                              [ 10.863525703445,  10.803369153451,  21.107487405279],
                              [ 10.86347192337 ,   9.196630846549,  23.388416345183],
                              [  8.888525703445,  10.803369153451,  24.528287750228],
                              [  8.88847192337 ,   9.196630846549,  26.809216690132]]*Angstrom

# Set up configuration
central_region = BulkConfiguration(
    bravais_lattice=central_region_lattice,
    elements=central_region_elements,
    cartesian_coordinates=central_region_coordinates
    )

deviceconfiguration_0_7 = DeviceConfiguration(
    central_region,
    [left_electrode, right_electrode],
    equivalent_electrode_lengths=[6.841600689897, 6.841600689897]*Angstrom,
    transverse_electrode_repetitions=[[3, 1], [3, 1]],
    )
deviceconfiguration_0_7_name = "deviceconfiguration_0_7"

nlsave('VFFSWGTPn.hdf5', deviceconfiguration_0_7)


# %% Set ForceFieldCalculator

# %% ForceFieldCalculator

potentialSet = QuantumATK_MTP_GST_2022_12()
calculator = TremoloXCalculator(parameters=potentialSet)


nlsave('VFFSWGTPn.hdf5', calculator)


# %% Set Calculator

deviceconfiguration_0_7.setCalculator(calculator)

deviceconfiguration_0_7.update()

nlsave('VFFSWGTPn.hdf5', deviceconfiguration_0_7)


# %% DynamicalMatrix

dynamical_matrix = DynamicalMatrix(
    configuration=deviceconfiguration_0_7,
    filename='VFFSWGTPn.hdf5',
    object_id='dm',
    calculator=calculator
)
dynamical_matrix.update()


# %% PhononTransmissionSpectrum

phonon_transmission_spectrum = PhononTransmissionSpectrum(
    dynamical_matrix=dynamical_matrix,
    configuration=deviceconfiguration_0_7
)
nlsave('VFFSWGTPn.hdf5', phonon_transmission_spectrum)


# %% TotalEnergy

total_energy = TotalEnergy(
    configuration=deviceconfiguration_0_7
)
nlsave('VFFSWGTPn.hdf5', total_energy)
